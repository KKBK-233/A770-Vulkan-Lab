"""从公开的纳秒样本和 Vulkan 计时块复算 A770 标量 FA 补丁的主要数据。"""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re
from statistics import mean, median, stdev

from analyze import ROOT, SIG, parse

DATA = ROOT / "stage32"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def bench():
    # 逐项复算每次 llama-bench 输出，排除把不同顺序、深度或 FA 设置混在一起的情况。
    raw = json.loads((DATA / "bench.json").read_bytes())
    samples = rows("throughput.csv") + rows("confirmation.csv")
    index = {(r["run"], r["depth"], r["task"], r["repeat"]): r for r in samples}
    assert len(index) == len(samples) == 320 and len(raw) == 30
    totals = defaultdict(list)
    for name, process in raw.items():
        args = process["args"]
        flags = dict(zip(args[0::2], args[1::2], strict=True))
        assert "-v" not in args and flags["-b"] == "2048" and flags["-ub"] == "512"
        mode = name.split("-")[-1]
        build = "candidate" if mode == "stage" else "stock"
        model = {"qwen2.5-3b-instruct-q4_k_m.gguf": "q25", "Qwen3-0.6B-Q8_0.gguf": "q3"}[flags["-m"]]
        for r in process["results"]:
            assert r["build_commit"] == "cc69a1f76-" + build
            assert "A770" in r["gpu_info"] and r["backends"] == "Vulkan"
            assert r["model_filename"] == flags["-m"] and r["type_k"] == r["type_v"] == "f16"
            assert r["n_ubatch"] == 512 and r["n_batch"] == 2048
            assert r["flash_attn"] == int(flags["-fa"]) == int(mode != "off")
            assert str(r["n_depth"]) in flags["-d"].split(",")
            p, g = r["n_prompt"], r["n_gen"]
            assert (p > 0) != (g > 0)
            task = f"pp{p}" if p else f"tg{g}"
            assert str(p or g) in flags["-p" if p else "-n"].split(",")
            ns = r["samples_ns"]
            assert len(ns) == int(flags["-r"]) and all(n > 0 for n in ns)
            rates = [(p+g) * 1e9 / n for n in ns]
            assert abs(mean(rates) - r["avg_ts"]) < 1e-5 and abs(stdev(rates) - r["stddev_ts"]) < 1e-5
            for j, (elapsed, speed) in enumerate(zip(ns, rates), 1):
                s = index.pop((name, str(r["n_depth"]), task, str(j)))
                assert (s["mode"], s["model"], s["fa"]) == (mode, model, flags["-fa"])
                assert int(s["time_ns"]) == elapsed and abs(float(s["tokens_per_sec"]) - speed) < 1e-6
            totals[name.startswith("extra-confirm"), model, r["n_depth"], task, mode].extend(rates)
    assert not index
    for independent, model, stock, staged in [(False, "q25", 603.93, 905.44), (True, "q25", 625.43, 906.37),
                                             (False, "q3", 545.89, 1180.80)]:
        groups = [totals[independent, model, 4096, "pp2048", m] for m in ("base", "stage")]
        assert all(len(values) == (10 if independent else 6) for values in groups)
        a, b = map(mean, groups)
        assert (round(a, 2), round(b, 2)) == (stock, staged)
        print(model, "BAAB" if independent else "ABBA", f"pp2048 d4096 {a:.2f} -> {b:.2f} ({100*(b/a-1):+.1f}%)")
    assert round(mean(totals[False, "q25", 4096, "pp2048", "off"]), 2) == 1385.04


def same_exe(reverse=False):
    # 这组固定了同一启动程序及全部依赖，仅允许 Vulkan 库摘要发生变化。
    filename = "same-exe-baab.json" if reverse else "same-exe.json"
    pair = json.loads((DATA / filename).read_bytes())
    stock, candidate = pair["files"]["stock"], pair["files"]["candidate"]
    assert len(stock) == 11 and stock.keys() == candidate.keys()
    assert {k for k in stock if stock[k] != candidate[k]} == {"ggml-vulkan.dll"}
    hashes = {(r["build"], r["file"]): r["sha256"] for r in rows("binaries.csv")}
    for tag, files in pair["files"].items():
        for name, digest in files.items():
            build = tag if name == "ggml-vulkan.dll" else "testbin"
            assert hashes[build, name] == digest

    samples = defaultdict(list)
    order = [("stock", 1), ("candidate", 1), ("candidate", 1), ("stock", 1), ("stock", 0)]
    if reverse:
        order = [("stock", 0), ("candidate", 1), ("stock", 1), ("stock", 1), ("candidate", 1)]
    for i, (run, (tag, fa)) in enumerate(zip(pair["runs"], order, strict=True), 1):
        result = run["result"]
        assert run["order"] == i and run["vulkan"] == tag and result["flash_attn"] == fa
        assert result["build_commit"] == "cc69a1f76-testbin" and result["backends"] == "Vulkan"
        assert "A770" in result["gpu_info"] and result["model_filename"] == "qwen2.5-3b-instruct-q4_k_m.gguf"
        assert result["type_k"] == result["type_v"] == "f16"
        assert (result["n_prompt"], result["n_depth"], result["n_gen"]) == (2048, 4096, 0)
        assert (result["n_batch"], result["n_ubatch"], result["n_threads"]) == (2048, 512, 6)
        ns = result["samples_ns"]
        assert len(ns) == 5 and min(ns) > 0
        speeds = [2048e9/n for n in ns]
        assert abs(mean(speeds) - result["avg_ts"]) < 1e-5 and abs(stdev(speeds) - result["stddev_ts"]) < 1e-5
        samples[tag, fa].extend(speeds)
    a, b, off = [mean(samples[k]) for k in (("stock", 1), ("candidate", 1), ("stock", 0))]
    expected = (686.30, 930.03, 1403.13) if reverse else (694.86, 929.24, 1407.82)
    assert tuple(round(x, 2) for x in (a, b, off)) == expected
    schedule = "BAAB" if reverse else "ABBA"
    print(f"Same executable {schedule}, pp2048 d4096 {a:.2f} -> {b:.2f} ({100*(b/a-1):+.1f}%), FA off {off:.2f}")


def traces():
    # 将每个计时块重新映射到预热、历史填充、实测提示词和 32 次逐字生成。
    table = rows("blocks.csv")
    assert len(table) == 312
    runs = {}
    for pos, mode in enumerate(("stock", "candidate", "candidate", "stock"), 1):
        for depth in (0, 4096):
            name = f"{pos}-{mode}-d{depth}"
            records = [r for r in table if r["run"] == name]
            blocks = parse(DATA / "profiles" / (name + ".log"), depth)
            for i, (row, block) in enumerate(zip(records, blocks, strict=True), 1):
                phase, n, kv, total, ops = block
                assert (int(row["block"]), row["phase"], int(row["query_rows"]), int(row["kv_padded"])) == (i, phase, n, kv)
                fa = sum(v[1] for k, v in ops.items() if k.startswith("FLASH_ATTN_EXT "))
                assert (float(row["gpu_us"]), float(row["fa_us"]), float(row["q4k_11008_vec_us"])) == (total, fa, ops.get(SIG, (0, 0))[1])
            for phase in ("pp512", "decode"):
                selected = [r for r in records if r["phase"] == phase]
                assert len(selected) == (1 if phase == "pp512" else 32)
                for col in ("gpu_us", "fa_us", "q4k_11008_vec_us"):
                    runs[pos, depth, phase, col] = sum(float(r[col]) for r in selected) / 1000
    for phase, expected in [("pp512", (688.37, 502.61, 496.84, 312.26)), ("decode", (418.08, 418.84, 124.60, 124.79))]:
        values = [mean(runs[i, 4096, phase, key] for i in order)
                  for key in ("gpu_us", "fa_us") for order in ((1, 4), (2, 3))]
        assert tuple(round(x, 2) for x in values) == expected
        print(phase, "d4096 GPU ms (stock, candidate), FA ms (stock, candidate)", expected)


def operators():
    # 初筛与双轮复测分别计算，每一组内只换 Vulkan 库，正值代表耗时缩短。
    grid = rows("guard-grid.csv")
    assert len(grid) == 76
    cases = defaultdict(dict)
    for r in grid:
        key = tuple(int(r[k]) for k in ("query_rows", "kv", "kv_heads", "mask"))
        assert int(r["iterations"]) > 0 and float(r["us_per_op"]) > 0
        cases[key][r["mode"]] = float(r["us_per_op"])
    assert len(cases) == 38
    target = [100*(1-v["stage"]/v["base"]) for (n, kv, _, mask), v in cases.items()
              if n == 512 and 2048 <= kv <= 16384 and mask]
    assert len(target) == 13 and min(target) > 0 and round(median(target), 2) == 34.65
    for session in ("1", "2"):
        by_shape = defaultdict(list)
        for r in rows("operator-repeats.csv"):
            if r["session"] == session:
                key = tuple(int(r[k]) for k in ("kv_heads", "kv", "mask"))
                assert int(r["runs"]) > 0 and float(r["us_per_op"]) > 0
                by_shape[key].append((int(r["round"]), r["build"], float(r["us_per_op"])))
        assert len(by_shape) == 9
        for (heads, kv, mask), rec in by_shape.items():
            assert [(pos, tag) for pos, tag, _ in rec] == [(1, "stock"), (2, "stage"), (3, "stage"), (4, "stock")]
            a, b, c, d = (us for _, _, us in rec)
            if (heads, kv, mask) in ((2, 4608, 1), (8, 4608, 1), (8, 2048, 1)):
                print("operator", session, heads, kv, f"{100*(1-(b+c)/(a+d)):.2f}%")
    libs = {(r["build"], r["file"]): r["sha256"] for r in rows("binaries.csv")}
    assert libs["testbin", "ggml-vulkan.dll"] == libs["candidate", "ggml-vulkan.dll"] != libs["stock", "ggml-vulkan.dll"]
    for lib in ("ggml.dll", "ggml-base.dll", "ggml-cpu.dll"):
        assert len({libs[tag, lib] for tag in ("testbin", "candidate", "stock")}) == 1


def balanced_grid(controls=False):
    # 每个进程等权，先检查每个形状都在两个顺序里出现，再比较复测和初筛的变化。
    order = ("base", "stage", "stage", "base", "stage", "base", "base", "stage")
    def shape(row):
        return tuple(int(row[k]) for k in ("query_rows", "kv", "kv_heads", "mask"))
    initial = defaultdict(dict)
    for row in rows("guard-grid.csv"):
        initial[shape(row)][row["mode"]] = float(row["us_per_op"])
    assert len(initial) == 38
    pairs = defaultdict(list)
    if controls:
        initial = {k: v for k, v in initial.items() if not (k[0] == 512 and 2048 <= k[1] <= 16384 and k[3])}
        assert len(initial) == 25
    prefix = "onlyctrl" if controls else "pairedgrid"
    records = rows("control-only.csv" if controls else "balanced-grid.csv")
    assert len(records) == len(initial)*len(order)
    for pos, mode in enumerate(order, 1):
        block = [r for r in records if int(r["order"]) == pos]
        assert list(map(shape, block)) == list(initial)
        for r in block:
            assert r["mode"] == mode and r["run"] == f"{prefix}{pos}-{mode}"
            assert int(r["iterations"]) > 0 and float(r["us_per_op"]) > 0
            pairs[shape(r)].append(float(r["us_per_op"]))

    results = {"control": []} if controls else {"target": [], "control": []}
    label = "controls alone" if controls else "balanced grid"
    # 分开核对正反顺序和相邻两次运行。保留边界反向波动，不能以均值代替一致性。
    def paired_saving(modes, times):
        a, b = [mean(t for m, t in zip(modes, times, strict=True) if m == tag) for tag in ("base", "stage")]
        return 100*(1-b/a)

    exceptions = []
    for key, times in pairs.items():
        n, kv, heads, mask = key
        group = "target" if n == 512 and 2048 <= kv <= 16384 and mask else "control"
        saved = paired_saving(order, times)
        results[group].append(saved)
        if group == "target":
            adjacent = [paired_saving(order[i:i+2], times[i:i+2]) for i in range(0, 8, 2)]
            if min(adjacent) <= 0:
                exceptions.append(key)
            if key == (512, 2048, 8, 1):
                halves = [paired_saving(order[i:i+4], times[i:i+4]) for i in (0, 4)]
                assert tuple(round(x, 2) for x in halves) == (6.22, -0.20)
                print(f"8 KV heads at 2048, ABBA {halves[0]:+.2f}%, BAAB {halves[1]:+.2f}%")
        if key in ((64, 4608, 2, 1), (1024, 4608, 2, 1), (512, 2048, 8, 1)):
            first = 100*(1-initial[key]["stage"]/initial[key]["base"])
            print(f"operator {n}x{kv} heads={heads}, saved first {first:+.2f}%, {label} {saved:+.2f}%")
    for name, values in results.items():
        title = label if controls else f"{label} {name}"
        print(f"{title}, n={len(values)}, saved min/median/max "
              f"{min(values):+.2f}% {median(values):+.2f}% {max(values):+.2f}%")
    assert len(results["control"]) == 25
    row384 = pairs[384, 4608, 2, 1]
    assert round(paired_saving(order, row384), 2) == (-2.92 if controls else 2.30)
    if controls:
        assert round(median(results["control"]), 2) == -0.15
        assert all(paired_saving(order[i:i+2], row384[i:i+2]) < 0 for i in range(0, 8, 2))
    else:
        assert len(results["target"]) == 13 and exceptions == [(512, 2048, 8, 1)]
        assert min(results["target"]) > 0 and round(median(results["target"]), 2) == 28.90
        assert round(median(results["control"]), 2) == 0.49


def correctness():
    # 全套结果按后端参数对应。新增形状在原版清单中缺席，其余各项要求状态完全一致。
    entries = rows("validation.csv")
    assert len(entries) == 6435
    assert Counter(r["stock"] for r in entries) == {"pass": 6420, "absent": 1, "unsupported": 14}
    assert Counter(r["candidate"] for r in entries) == {"pass": 6421, "unsupported": 14}
    for row in entries:
        if row["stock"] == "absent":
            assert row["candidate"] == "pass"
            assert row["op_params"].startswith("hsk=128,hsv=128,nh=2,nr23=[8,1],kv=4608,nb=512,mask=1,")
            assert "prec=f32,type_K=f16,type_V=f16,permute=[0,2,1,3]" in row["op_params"]
        else:
            assert row["stock"] == row["candidate"]
    print("FLASH_ATTN_EXT results: 6420 stock, 6421 candidate, same 14 unsupported")


def distributions():
    # 检查归档中的摘要及计数，几个 GB 的原始 .kld 不随仓库分发。
    records = rows("distributions.csv")
    assert len(records) == 3 and sum(int(r["predictions"]) for r in records) == 18679
    for r in records:
        assert r["matched"] == "True" and re.fullmatch("[0-9a-f]{64}", r["sha256"])
        assert int(r["bytes_each"]) > 0


def verify():
    if not __debug__:
        raise RuntimeError("请使用标准 Python 解释器运行校验，去掉 -O 选项")
    bench()
    same_exe()
    same_exe(reverse=True)
    traces()
    operators()
    balanced_grid()
    balanced_grid(controls=True)
    distributions()
    correctness()
    print("A770 stage32 measurements OK")


if __name__ == "__main__":
    verify()

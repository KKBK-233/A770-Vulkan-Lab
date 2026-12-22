"""只对实验目录中固定的 b13633 源码副本添加可选测试路径和后端样例。"""
from pathlib import Path
import hashlib
ROOT=Path(__file__).resolve().parents[1]
src=ROOT/'work/llama.cpp-b13633'
def inject(file,sha,anchor,block):
    target=src/file
    raw=target.read_bytes()
    if block.encode() in raw:return
    assert hashlib.sha256(raw).hexdigest()==sha and raw.count(anchor.encode())==1
    target.write_bytes(raw.replace(anchor.encode(),(block+anchor).encode()))
# 限定设备、数据类型、KV 范围和 512 行输入，保留原有共享内存容量检查
inject('ggml/src/ggml-vulkan/ggml-vulkan.cpp','1a6567674e25b239cef78e930e9e7c0875c5a433543c015b75c077a815d59ad4',
       '    if ((!reduce_block_rows || result.q_in_regs)', """
    if (device->vendor_id == VK_VENDOR_ID_INTEL && device->properties.deviceID == 0x56a0 &&
        device->driver_id == vk::DriverId::eIntelProprietaryWindows && device->fp16 && !kv_rows &&
        hsk == 128 && hsv == 128 && k_type == GGML_TYPE_F16 && v_type == GGML_TYPE_F16 &&
        n_rows == 512 && n_kv >= 2048 && n_kv <= 6144 && n_kv % 512 == 0 &&
        result.workgroup_size == 128 && result.block_rows == 8 && result.row_split == 8 && result.d_split == 8) {
        static const bool lab_staged = getenv("A770_LAB_STAGE16") != nullptr;
        if (lab_staged) {
            vk_fa_tuning_params staged = result;
            staged.block_cols = 16;
            staged.shmem_staging = 1;
            if (ggml_vk_flash_attn_scalar_shmem_support(device, staged, hsk, hsv, f32acc, k_type, v_type)) {
                result = staged;
                static const bool trace = getenv("A770_LAB_TRACE") != nullptr;
                if (trace) {
                    GGML_LOG_INFO("A770_LAB_STAGE16 rows=%u kv=%u f32acc=%u\\n", n_rows, n_kv, unsigned(f32acc));
                }
            }
        }
    }

""")
# 使用上游原始的 CPU 比对逻辑，增加 GQA、掩码、两种布局和门槛外的对照
inject('tests/test-backend-ops/attention.cpp','58a4eac80ecb8dede75931c8c36331a523483187e05a9f3a2bce17cdab13a062',
       '    // prefill-shaped cases with long KV',"""
    for (int kv : { 1536, 2048, 2560, 3072, 3584, 4096, 4608, 5120, 5632, 6144 }) {
        test_cases.emplace_back(new test_flash_attn_ext(128, 128, 2, {8, 1}, kv, 512, true, false,
                0, 0, GGML_PREC_F32, GGML_TYPE_F16, GGML_TYPE_F16, {0, 2, 1, 3}));
    }
    test_cases.emplace_back(new test_flash_attn_ext(128, 128, 2, {8, 1}, 4608, 512, false));
    test_cases.emplace_back(new test_flash_attn_ext(128, 128, 2, {8, 1}, 4608, 512, true, false,
            0, 0, GGML_PREC_F32, GGML_TYPE_Q8_0, GGML_TYPE_Q8_0));

""")
# MSVC 19.42 对条件表达式中的数组引用做指针衰减。先选地址再解引用，保留两个元素的数组类型。
cpp=src/'ggml/src/ggml-vulkan/ggml-vulkan.cpp'
raw=cpp.read_bytes()
for feature,tail in [('ocp_fp4','ocp'),('float8_native','native'),('bf16_native','native')]:
    old=f'(device->{feature} ? NAME ## _{tail}[REDUC] : NAME[REDUC])'.encode()
    new=f'(*(device->{feature} ? &NAME ## _{tail}[REDUC] : &NAME[REDUC]))'.encode()
    assert raw.count(old)+raw.count(new)==1
    raw=raw.replace(old,new)
cpp.write_bytes(raw)

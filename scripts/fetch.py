"""下载到实验目录，校验固定摘要，避免覆盖已有运行环境。"""
import argparse,hashlib,subprocess,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
assets=[
('model','models/qwen2.5-3b-instruct-q4_k_m.gguf','https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/resolve/7dabda4d13d513e3e842b20f0d435c732f172cbe/qwen2.5-3b-instruct-q4_k_m.gguf','626b4a6678b86442240e33df819e00132d3ba7dddfe1cdc4fbb18e0a9615c62d',None),
('b13269','downloads/llama-b13269-bin-win-vulkan-x64.zip','https://github.com/ggml-org/llama.cpp/releases/download/b13269/llama-b13269-bin-win-vulkan-x64.zip','54d8616d3d0578d1244d015a2a8c3402da8acff10c6e5be25f439ba4f4ff48d9','runtimes/b13269'),
('b13633','downloads/llama-b13633-bin-win-vulkan-x64.zip','https://github.com/ggml-org/llama.cpp/releases/download/b13633/llama-b13633-bin-win-vulkan-x64.zip','f6ce1b9f69592c7b8e172fc2fd4538ab7df3b3922b87c2a76699fd41f27ae5dc','runtimes/b13633'),
('source','downloads/llama-b13633.zip','https://codeload.github.com/ggml-org/llama.cpp/zip/refs/tags/b13633','bce3296c6a0ce749db91f533cc3ac0cb6449b7428a0037068d3ba744cc69db3d','work'),
('source','downloads/vk-evolve.zip','https://codeload.github.com/AccursedGalaxy/vk-evolve/zip/452c2375315110e3be5a0e06f5fe71c7da1a561e','47d7293eb82630a0a211056514fa50f88f350d1c05922ddeeb7cb4be6fe06a10','work'),
]
def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('items',nargs='+',choices=['model','b13269','b13633','source'])
    a=p.parse_args()
    for label,name,url,sha,dest in assets:
        if label not in a.items:continue
        target=ROOT/name
        target.parent.mkdir(exist_ok=True,parents=True)
        path=target if target.exists() else target.with_suffix(target.suffix+'.part')
        if path!=target:
            subprocess.run(['curl.exe','-fsSL','--retry','3','-C','-',url,'-o',str(path)],check=True)
        if digest(path)!=sha:raise ValueError(f'{name} 文件校验失败，停止处理')
        if path!=target:path.rename(target)
        print('SHA256 OK',name)
        if dest:
            with zipfile.ZipFile(target) as z:
                folder=ROOT/dest
                if any((folder/n).is_file() for n in z.namelist()):
                    print('保留已有目录',dest)
                    continue
                z.extractall(folder)

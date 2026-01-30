import torch
import time
import argparse
import sys

def keep_gpu_busy(gpu_id, memory_gb):
    try:
        # 设置指定的 CUDA 设备
        device = torch.device(f"cuda:{gpu_id}")
        
        print(f"--- 正在启动占用程序 ---")
        print(f"目标显卡: CUDA:{gpu_id}")
        print(f"计划占用显存: {memory_gb} GB")

        # 1. 分配显存 (1GB 约等于 1024^3 / 4 个 float32 元素)
        # 我们稍微留一点余量
        n_elements = int((memory_gb * 1024**3) / 4)
        dummy_tensor = torch.empty(n_elements, dtype=torch.float32, device=device)
        print(f"成功在 CUDA:{gpu_id} 上分配了 {memory_gb}GB 显存")

        # 2. 持续循环，定期进行极小计算以保持活跃
        print("程序已进入循环，按 Ctrl+C 停止...")
        while True:
            # 执行一个极小的操作，防止某些系统检测到内核完全闲置
            dummy_tensor[0:10] += 0.0001
            
            # 每 60 秒打印一次心跳（可选）
            current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
            print(f"[{current_time}] 显卡 CUDA:{gpu_id} 仍在运行中...")
            
            time.sleep(60)

    except RuntimeError as e:
        print(f"错误: 无法访问 CUDA:{gpu_id}。请检查驱动或编号是否正确。")
        print(e)
    except KeyboardInterrupt:
        print("\n检测到退出指令，正在释放显存并关闭...")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AutoDL 显卡保活脚本")
    parser.add_argument("--cuda", type=int, default=0, help="CUDA 编号 (默认: 0)")
    parser.add_argument("--mem", type=float, default=0.5, help="占用显存大小 GB (默认: 0.5)")
    
    args = parser.parse_args()

    # 检查是否有显卡可用
    if not torch.cuda.is_available():
        print("错误: 当前环境未检测到显卡！")
        sys.exit(1)
        
    keep_gpu_busy(args.cuda, args.mem)

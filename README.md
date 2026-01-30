# keep_gpu_busy

运行脚本：

如果你想占用 0 号显卡，占用 0.5GB 显存：
```
python keep_gpu.py --cuda 0 --mem 0.5
```
如果你想占用 1 号显卡（多卡环境），占用 2GB 显存：

```
python keep_gpu.py --cuda 1 --mem 2
```

后台运行（推荐）： 如果你想在关掉终端后脚本依然运行，可以使用 nohup 或 screen/tmux：

```
nohup python keep_gpu.py --cuda 0 --mem 0.5 > gpu_keep.log 2>&1 &
```

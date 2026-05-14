import os
from pathlib import Path
from PIL import Image
from tqdm import tqdm

def create_fixed_apng():
    desktop_path = Path.home() / "Desktop"
    input_folder = desktop_path / "play"
    output_path = desktop_path / "fixed_animation.png"

    if not input_folder.exists():
        print(f"找不到資料夾：{input_folder}")
        return

    # 1. 取得圖片並排序
    images = sorted([f for f in input_folder.glob("*.png")])
    if not images:
        print("沒有圖片！")
        return

    # 2. 讀取影格並強制統一格式
    frames = []
    print("正在優化影格...")
    for img_path in tqdm(images, desc="讀取中"):
        img = Image.open(img_path).convert('RGBA')
        frames.append(img)

    # 3. 執行儲存（關鍵修正點）
    print("正在生成 APNG，請稍候...")
    frames[0].save(
        output_path,
        save_all=True,
        append_images=frames[1:],
        duration=42, 
        loop=0,
        optimize=False,   # 如果還會閃爍，先將 optimize 設為 False 試試看
        disposal=2,      # 關鍵修正：2 代表每一幀播放完就清空，不留殘影
        blend=0          # 0 代表直接覆蓋，不會跟前一幀混合
    )

    print(f"修正完成！請查看桌面上的 fixed_animation.png")

if __name__ == "__main__":
    create_fixed_apng()
import os
import shutil
from tqdm import tqdm

# 元の .jgw ファイルがあるディレクトリ
jgw_dir = "/Users/kimura2003/Downloads/Research/image/hachinohe/hachinohe"

# 画像の保存先ディレクトリ
image_dir = "/Users/kimura2003/Downloads/Research/image/hachinohe/images"

# 対象となる .jgw ファイルを取得
jgw_files = [f for f in os.listdir(jgw_dir) if f.endswith(".jgw")]

for jgw_file in tqdm(jgw_files, desc="📄 Copying .jgw files"):
    src = os.path.join(jgw_dir, jgw_file)
    dst = os.path.join(image_dir, jgw_file)
    shutil.copy2(src, dst)

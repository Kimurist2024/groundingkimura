import os
import requests
from tqdm import tqdm

# .jgwファイルがある場所
jgw_dir = "/Users/kimura2003/Downloads/Research/image/hachinohe/hachinohe"

# ダウンロード先
out_dir = "/Users/kimura2003/Downloads/Research/image/hachinohe/2011"
os.makedirs(out_dir, exist_ok=True)

# 正しい画像ベースURL（JPEG専用）
base_url = "https://saigai.gsi.go.jp/h23taiheiyo-ok/ortho/hachinohe/Ortho_JPEG/"

# .jgwファイルから名前抽出
jgw_files = [f for f in os.listdir(jgw_dir) if f.endswith(".jgw")]

for jgw_file in tqdm(jgw_files, desc="📥 Downloading .jpg images"):
    jpg_name = jgw_file.replace(".jgw", ".jpg")
    url = base_url + jpg_name
    out_path = os.path.join(out_dir, jpg_name)

    try:
        r = requests.get(url, timeout=20)
        if r.status_code == 200:
            with open(out_path, "wb") as f:
                f.write(r.content)
            print(f"✅ Downloaded: {jpg_name}")
        else:
            print(f"❌ Not found: {jpg_name}")
    except Exception as e:
        print(f"⚠️ Error downloading {jpg_name}: {e}")

import os
import sys
import torch
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# segment_anything をインポート可能にする
sys.path.append(os.path.join(os.path.dirname(__file__), "segment-anything"))

from segment_anything.build_sam import sam_model_registry
from segment_anything.predictor import SamPredictor
from GroundingDINO.groundingdino.util.inference import load_model, predict
from GroundingDINO.groundingdino.datasets.transforms import Compose, RandomResize, ToTensor, Normalize

# === デバイス設定 ===
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# === パス設定 ===
image_path = "image/hachinohe/2011/20110907-10-HF713-a2.jpg"
grounding_dino_config_path = "GroundingDINO/groundingdino/config/GroundingDINO_SwinT_OGC.py"
grounding_dino_checkpoint_path = "GroundingDINO/weights/groundingdino_swint_ogc.pth"
sam_checkpoint_path = "segment-anything/weights/sam_vit_h.pth"

# === チェック：ファイル存在確認 ===
for path in [image_path, grounding_dino_config_path, grounding_dino_checkpoint_path, sam_checkpoint_path]:
    if not os.path.exists(path):
        raise FileNotFoundError(f"ファイルが見つかりません: {path}")

# === テキストプロンプトとしきい値 ===
text_prompt = "road"
box_threshold = 0.3
text_threshold = 0.25

# === GroundingDINO モデルの読み込み ===
dino_model = load_model(
    grounding_dino_config_path,
    grounding_dino_checkpoint_path,
    device=device
)

# === 画像読み込みと変換 ===
image_pil = Image.open(image_path).convert("RGB")
image_np = np.array(image_pil)

# === GroundingDINO用のTransform ===
transform = Compose([
    RandomResize([800], max_size=1333),
    ToTensor(),
    Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])
image_tensor, _ = transform(image_pil, None)

# === GroundingDINOによる物体検出 ===
boxes, logits, phrases = predict(
    model=dino_model,
    image=image_tensor.to(device),
    caption=text_prompt,
    box_threshold=box_threshold,
    text_threshold=text_threshold,
    device=device
)

if len(boxes) == 0:
    print("対象が検出されませんでした。")
    exit()

# === SAMモデルのセットアップ ===
sam = sam_model_registry["vit_h"](checkpoint=sam_checkpoint_path).to(device)
predictor = SamPredictor(sam)
predictor.set_image(image_np)

# === 検出ボックスをSAM用に変換し、マスクを取得 ===
transformed_boxes = predictor.transform.apply_boxes_torch(boxes, image_np.shape[:2]).to(device)
masks, _, _ = predictor.predict_torch(
    point_coords=None,
    point_labels=None,
    boxes=transformed_boxes,
    multimask_output=False
)

# === 結果の可視化 ===
plt.figure(figsize=(10, 10))
plt.imshow(image_np)
for mask in masks:
    plt.imshow(mask[0].cpu().numpy(), alpha=0.5)
plt.title("Detected: road")
plt.axis('off')
plt.show()

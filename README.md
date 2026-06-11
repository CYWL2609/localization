zzz


## 🗂️ Dataset Preparation

LIDMark is trained on CelebA-HQ and evaluated on both CelebA-HQ and LFW. We do not own the copyright to these datasets. Please download them directly from their official websites. Please follow the steps below to prepare your data environment.
### 1. Image Data
Download the official datasets and pre-process (crop and resize) the images into **128×128** and **256×256** resolutions.

* [Download CelebA-HQ](https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html)
* [Download LFW](https://vis-www.cs.umass.edu/lfw/)

### 2. LIDMark Data
To facilitate reproduction, we provide the pre-generated paired LIDMark data (`.npy` files) used in our experiments. Download and extract the package into the `./dataset/` directory.

* 🇨🇳 **Baidu Netdisk:** [Download LIDMark Data](https://pan.baidu.com/s/18l3Vj-H0YMMP6CivDPPSKg?pwd=VPSG) (Password: `VPSG`)
* 🌍 **Google Drive:** [Download LIDMark Data](https://drive.google.com/file/d/1V3JrZ7vHoEkDYWxpiODF62ovd5PXPfvC/view?usp=sharing)

### 3. Final Directory Layout
Ensure your project structure matches the hierarchy below before starting the training or evaluation process:
```text
LIDMark/dataset/
├── image/
│   ├── celeba-hq_{128, 256}/    # image data (*.jpg) at 128x128 & 256x256
│   │   ├── train/
│   │   ├── val/
│   │   └── test/
└── watermark_152/
    └── celeba-hq/
        ├── {128, 256}/          # paired LIDMark data (*.npy)
        │   ├── train/
        │   ├── val/
        │   └── test/
```


## 💻 Environment Setup

We recommend using **Anaconda** or **Miniconda** to manage the Python environment.

```bash
# 1. Create and activate a new environment with Python 3.8
conda create -n LIDMark python=3.8 -y
conda activate LIDMark

# 2. Install PyTorch (Conda is recommended for CUDA compatibility)
conda install pytorch==2.1.2 torchvision==0.16.2 torchaudio==2.1.2 pytorch-cuda=11.8 -c pytorch -c nvidia

# 3. Install the remaining dependencies
pip install -r requirements.txt
```


## 🎭 Deepfake Manipulation Operator

Within our stochastic manipulation operator, we employ SimSwap, UniFace, CSCS, and StarGAN-v2 as the deepfake manipulations during training. For testing, we further incorporate InfoSwap as an unseen manipulation method.

> **Note:** Due to licensing restrictions, we do not redistribute the source code or pre-trained weights of these third-party methods. Please visit their official repositories to download the necessary checkpoints and for implementation details.

* [SimSwap](https://github.com/neuralchen/SimSwap)
* [UniFace](https://github.com/xc-csc101/UniFace)
* [CSCS](https://github.com/ICTMCG/CSCS)
* [StarGAN-v2](https://github.com/clovaai/stargan-v2)
* [InfoSwap](https://github.com/GGGHSL/InfoSwap-master)

**Setup:** After downloading the pre-trained checkpoints from the respective official repositories, please extract and organize them into the `./model/` directory as follows:
```
LIDMark/
├── model/
│   ├── SimSwap/
│   ├── UniFace/
│   ├── CSCS/
│   ├── StarGAN/
│   └── InfoSwap/
```


---
## 🚀 Training

**Stage 1:** Pre-training on common distortions. In this stage, the framework is trained from scratch. The primary objective is to establish high imperceptibility and robustness against standard image processing operations as defined in `train_distortions.yaml`.

```bash
# Train on 128x128 resolution
python main.py train_distortions --res 128

# Train on 256x256 resolution
python main.py train_distortions --res 256
```
**Stage 2:** Fine-tuning on Deepfake Manipulations. Building upon the pre-trained weights from Stage 1, this stage further optimizes the model to survive aggressive facial manipulations. The framework is fine-tuned against a diverse set of deepfake generators to ensure the LIDMark remains retrievable after identity swapping or reenactment.<br>
**Note:** Ensure the pre-trained checkpoints from Stage 1 are available in the `./weights/<res>_152/checkpoints_distortions/` directory before initiating this stage.
```
# Fine-tune on 128x128 resolution
python main.py tune_deepfakes --res 128

# Fine-tune on 256x256 resolution
python main.py tune_deepfakes --res 256
```


## 📊 Testing

The unified test script comprehensively evaluates the framework's performance across three key dimensions: watermark invisibility, robustness against common distortions, and robustness against deepfake manipulations.
```
# Evaluate on 128x128 resolution
python main.py test --res 128

# Evaluate on 256x256 resolution
python main.py test --res 256
```

---
## 🎨 Visualization Results

<div align="center"> <img width="1000" alt="Visualization of key modules" src="demo_file/image3.png"> </div>

> **Fig. 3: Visual assessment of LIDMark robustness and imperceptibility.**
---









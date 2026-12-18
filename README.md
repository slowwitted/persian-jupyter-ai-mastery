<div dir="rtl">

# راهنمای جامع، علمی و عملی Jupyter Notebook و هوش مصنوعی (سطح کارشناسی ارشد و دکتری)

این مخزن یک **مرجع کامل، پروژه‌محور و آزمایشگاهی در ۱۵ ماژول** برای دانشجویان و پژوهشگران هوش مصنوعی، علم داده، یادگیری ماشین، یادگیری عمیق، بینایی ماشین، علوم شناختی و مدل‌های زبانی بزرگ (LLM) است.

تمام نوت‌بوک‌ها به زبان **فارسی استاندارد (راست‌چین با رعایت کامل BiDi برای اصطلاحات انگلیسی و فرمول‌های LaTeX)** طراحی شده‌اند و علاوه بر شهود، ریاضیات دقیق و کدهای قابل اجرا، شامل **نکات تجربی و آزمایشگاهی («آنچه در کتاب‌های درسی نمی‌گویند»)** هستند.

---

## فهرست کامل ۱۵ ماژول دوره و قالب‌های آماده

| بخش / ماژول | لینک نوت‌بوک | سرفصل‌های کلیدی |
| :--- | :--- | :--- |
| **قالب‌ها** | [`templates/`](templates/) | قالب نوت‌بوک فارسی/RTL، فایل `custom_rtl.css` و ماژول نمودار فارسی `persian_plot.py` |
| **ماژول ۰** | [`00_jupyter_professional_setup.ipynb`](00_Setup_and_Jupyter/00_jupyter_professional_setup.ipynb) | Anaconda/Miniconda/`uv`/`venv`، اجرای حرفه‌ای در JupyterLab و VS Code، میانبرها، Magic Commands، جهنم State مخفی و دیباگینگ |
| **ماژول ۱** | [`01_markdown_latex_rtl_mastery.ipynb`](01_Markdown_LaTeX_and_Persian_RTL/01_markdown_latex_rtl_mastery.ipynb) | Markdown کامل (بولد، بولت، جداول Markdown/HTML/Pandas)، LaTeX، ۵ قانون طلایی RTL/BiDi فارسی و خروجی PDF فارسی بدون خطا |
| **ماژول ۲** | [`02_visualization_and_complete_statistics.ipynb`](02_Visualization_and_Statistics/02_visualization_and_complete_statistics.ipynb) | **آمار جامع** (میانگین، میانه، مد، واریانس، انحراف معیار، IQR، MAD، چولگی، کشیدگی، همبستگی، CLT، آزمون‌های فرضیه، Cohen's d، Bootstrap، McNemar و Friedman) + مصورسازی در تراز مقاله و نمودارهای فارسی |
| **ماژول ۳** | [`03_kaggle_huggingface_colab_github.ipynb`](03_Platforms_Kaggle_HF_Colab_GitHub/03_kaggle_huggingface_colab_github.ipynb) | آموزش کامل **Kaggle، Hugging Face، Google Colab** (GPU رایگان، Checkpoint ضد-قطع، Streaming) و یافتن/اجرای کدهای پژوهشی در **GitHub و Papers With Code** |
| **ماژول ۴** | [`04_end_to_end_ai_project_workflow.ipynb`](04_End_to_End_AI_Project_Workflow/04_end_to_end_ai_project_workflow.ipynb) | شروع و پیشبرد پروژه واقعی AI: جمع‌آوری دیتاست، لیبل‌زنی علمی (Cohen's Kappa و Active Learning)، اثبات زنده **Data Leakage**، `GroupKFold` و Experiment Tracking |
| **ماژول ۵** | [`05_classical_ai_search_probabilistic.ipynb`](05_Classical_AI_Search_and_Probabilistic/05_classical_ai_search_probabilistic.ipynb) | هوش مصنوعی کلاسیک: $A^*$، Simulated Annealing، GA، CSP، Minimax + Alpha-Beta، MCTS، شبکه‌های بیزی، الگوریتم Viterbi (HMM) و MCMC |
| **ماژول ۶** | [`06_machine_learning_complete.ipynb`](06_Machine_Learning_Complete/06_machine_learning_complete.ipynb) | یادگیری ماشین کامل: Bias-Variance، Ridge/Lasso، SVM، Ensemble (**XGBoost/LightGBM/CatBoost/Stacking**)، DBSCAN/PCA/Isolation Forest، Threshold Tuning، کالیبراسیون، Optuna و SHAP |
| **ماژول ۷** | [`07_deep_learning_pytorch_mastery.ipynb`](07_Deep_Learning_and_PyTorch/07_deep_learning_pytorch_mastery.ipynb) | یادگیری عمیق و PyTorch: Backpropagation دستی از صفر، BatchNorm/LayerNorm/RMSNorm، AdamW، **Transformer از صفر**، GNN/VAE/GAN/Diffusion و پروتکل دیباگ آزمایشگاهی |
| **ماژول ۸** | [`08_computer_vision_mastery.ipynb`](08_Computer_Vision/08_computer_vision_mastery.ipynb) | بینایی ماشین: OpenCV کلاسیک (تله BGR/RGB)، `timm`، IoU/NMS از صفر، YOLO/DETR، U-Net + Dice Loss، SAM، ViT/CLIP/DINOv2 و Albumentations/MixUp/CutMix |
| **ماژول ۹** | [`09_cognitive_science_and_compneuro.ipynb`](09_Cognitive_Science_and_CompNeuro/09_cognitive_science_and_compneuro.ipynb) | علوم شناختی و علوم اعصاب محاسباتی: مدل DDM، یادگیری Rescorla-Wagner + Parameter Recovery، پردازش سیگنال EEG (فیلتر ۵۰ هرتز، Welch PSD، MNE) و تحلیل RSA |
| **ماژول ۱۰** | [`10_reinforcement_learning_mastery.ipynb`](10_Reinforcement_Learning/10_reinforcement_learning_mastery.ipynb) | یادگیری تقویتی: MDP، مقایسه زنده Q-Learning و SARSA روی Cliff Walking، DQN، REINFORCE، PPO و پیوند با **RLHF و GRPO** |
| **ماژول ۱۱** | [`11_time_series_and_speech_processing.ipynb`](11_Time_Series_and_Speech_Processing/11_time_series_and_speech_processing.ipynb) | سری‌های زمانی (آزمون ADF، نشت زمانی `.shift(1)`، پیش‌بینی Lag/Rolling) + پردازش صوت و گفتار (STFT/Mel-Spectrogram، Whisper، Wav2Vec2 و پیاده‌سازی WER) |
| **ماژول ۱۲** | [`12_llms_rag_and_finetuning.ipynb`](12_LLMs_NLP_and_FineTuning/12_llms_rag_and_finetuning.ipynb) | مدل‌های زبانی بزرگ (BPE فارسی، RoPE، KV-Cache، FlashAttention)، RAG حرفه‌ای (Hybrid Search + RRF + Reranker)، ارزیابی LLM-as-a-Judge و **Fine-tuning عملی (LoRA/QLoRA/SFT/DPO)** + ماشین‌حساب VRAM |
| **ماژول ۱۳** | [`13_using_ai_tools_scientifically.ipynb`](13_Using_AI_Tools_Scientifically/13_using_ai_tools_scientifically.ipynb) | استفاده علمی و مهندسی از ابزارهای AI در پژوهش، ۵ سپر دفاعی در برابر توهم و باگ خاموش، تست عددی گرادیان و قالب‌های پرامپت پژوهشی |
| **ماژول ۱۴** | [`14_r_and_matlab_integration.ipynb`](14_R_and_MATLAB_Integration/14_r_and_matlab_integration.ipynb) | کار با **R** (`IRkernel` و `rpy2`، `tidyverse`، `lme4`) و **MATLAB / GNU Octave** در Jupyter + جدول جامع معادل‌سازی MATLAB به Python |

---

## شروع سریع

```bash
conda create -n ai-lab python=3.11 -y
conda activate ai-lab
pip install -r requirements.txt
jupyter lab
```

</div>

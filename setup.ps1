# Criar requirements.txt
@"
# Visão Computacional e Machine Learning
ultralytics==8.0.196           # YOLOv8
opencv-python==4.8.1.78        # OpenCV
torch>=1.13.0                  # PyTorch (YOLO dependency)
torchvision>=0.14.0            # PyTorch Vision
numpy>=1.21.0                  # Computação numérica
Pillow>=9.0.0                  # Processamento de imagem
matplotlib>=3.5.0              # Visualizações
seaborn>=0.11.0                # Plots estatísticos

# API e Requests
requests>=2.28.0               # HTTP requests para PokéAPI
aiohttp>=3.8.0                 # Async HTTP client
python-dotenv>=0.19.0          # Variáveis de ambiente
fastapi>=0.95.0                # API framework (se quiser criar API)
uvicorn>=0.20.0                # ASGI server

# Controle de Tela e Automação
pyautogui>=0.9.53              # Automação de mouse/teclado
mss>=6.1.0                     # Screenshot rápido
pynput>=1.7.6                  # Input monitoring
keyboard>=0.13.5               # Hotkeys globais

# Data Science e Análise
pandas>=1.4.0                  # Manipulação de dados
scikit-learn>=1.1.0            # Machine learning utils
scipy>=1.9.0                   # Computação científica

# Logging e Debugging
loguru>=0.6.0                  # Logging avançado
rich>=12.0.0                   # Terminal colorido
tqdm>=4.64.0                   # Progress bars

# Testes
pytest>=7.0.0                  # Framework de testes
pytest-asyncio>=0.21.0         # Testes async
coverage>=6.0.0                # Cobertura de código

# Utilitários
pyyaml>=6.0                    # Arquivos de configuração
click>=8.0.0                   # CLI interface
pathlib2>=2.3.7                # Path utilities (Python <3.4)
"@ | Out-File -Encoding utf8 requirements.txt

Write-Host "requirements.txt criado com sucesso."

# Instalar pacotes
Write-Host "Instalando dependencias..."
pip install -r requirements.txt

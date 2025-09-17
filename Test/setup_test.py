#teste de setup

"""
Script para verificar se todas as dependências foram instaladas corretamente
"""

def test_imports():
    """testa se os importes estao funcionando"""
    print("testando imports")
    try:
        import cv2
        print("✅ OpenCV:", cv2.__version__)
        
        import ultralytics
        from ultralytics import YOLO
        print("✅ Ultralytics (YOLO):", ultralytics.__version__)
        
        import torch
        print("✅ PyTorch:", torch.__version__)
        print("   🔥 CUDA disponível:", torch.cuda.is_available())
        
        # API e requests
        import requests
        print("✅ Requests:", requests.__version__)
        
        # Automação
        import pyautogui
        print("✅ PyAutoGUI:", pyautogui.__version__)
        
        import mss
        print("✅ MSS para screenshots")
        
        # Data Science
        import numpy as np
        print("✅ NumPy:", np.__version__)
        
        import pandas as pd
        print("✅ Pandas:", pd.__version__)
        
        # Utilities
        from loguru import logger
        print("✅ Loguru para logging")
        
        from rich.console import Console
        print("✅ Rich para terminal colorido")
    except ImportError as e:
        print(f"❌ Erro ao importar: {e}")
        return False
    return True

def test_yolo_download():
    """Testa download do modelo YOLO"""
    print("\n🤖 Testando download do YOLO...")

    try:

        #baixando automaticamente o yolo
        model = YOLO('yolov8n.pt')
        print("✅ YOLOv8 nano baixado com sucesso!")

        import numpy as np
        dummy_image = np.zeros((640,640,3),dtype=np.uint8)
        results = model(dummy_image)
        print("✅ Inferência YOLO funcionando!")
    except Exception as e:
        print(f"❌ Erro no YOLO: {e}")
        return False
    return True

def test_pokeapi():
    try:
        import requests

        response = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu", timeout=10)
        if requests.status_codes == 200:
            data = response.json()
            print(f"✅ PokéAPI funcionando! Testado com: {data['name']}")
        else:
            print(f"❌ PokéAPI retornou status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erro na PokéAPI: {e}")
        return False
    return True

def test_screenshot():
    """Testa captura de tela"""
    print("\n📸 Testando captura de tela...")

    try:
        import mss
        with mss.mss() as sct:
            #captura tela toda

            screenshot = sct.grab(sct.monitors[0])
            print(f"✅ Screenshot capturada: {screenshot.width}x{screenshot.height}")
    except Exception as e:
        print(f"❌ Erro na captura: {e}")
        return False
    return True

if __name__ == "__main__":
    print("🎮 Verificação do Setup - Pokémon AI Bot\n")

    todos_passou = True

    tests = [
        ("Imports", test_imports),
        ("YOLO", test_yolo_download),  
        ("PokéAPI", test_pokeapi),
        ("Screenshot", test_screenshot)
    ]

    for test_name, test_func in tests:
        if not test_func:
            todos_passou = False
    print("\n" + "="*50)

    if todos_passou:
        print("🎉 SUCESSO! Todos os testes passaram!")
        print("🚀 Seu ambiente está pronto para desenvolvimento!")
    else:
        print("❌ FALHA! Alguns testes falharam.")
        print("📋 Verifique as mensagens de erro acima.")
    print("="*50)
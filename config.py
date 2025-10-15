"""
Configuración de credenciales de Azure
======================================
Lee las credenciales desde variables de entorno (.env)
"""

import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()


def get_azure_config():
    """
    Obtiene la configuración de Azure desde variables de entorno.
    
    Returns:
        dict: Configuración de Azure
    
    Raises:
        ValueError: Si faltan variables requeridas
    """
    required_vars = [
        'AZURE_SUBSCRIPTION_ID',
        'AZURE_RESOURCE_GROUP',
        'AZURE_WORKSPACE_NAME'
    ]
    
    missing = [var for var in required_vars if not os.getenv(var)]
    
    if missing:
        raise ValueError(
            f"Faltan variables de entorno: {', '.join(missing)}\n"
            "Crea un archivo .env basado en .env.example"
        )
    
    return {
        'subscription_id': os.getenv('AZURE_SUBSCRIPTION_ID'),
        'resource_group': os.getenv('AZURE_RESOURCE_GROUP'),
        'workspace_name': os.getenv('AZURE_WORKSPACE_NAME'),
        'compute_name': os.getenv('AZURE_COMPUTE_NAME', 'cpu-cluster'),
        'compute_size': os.getenv('AZURE_COMPUTE_SIZE', 'STANDARD_DS12_V2')
    }


if __name__ == "__main__":
    try:
        config = get_azure_config()
        print("✅ Configuración cargada:")
        print(f"  - Workspace: {config['workspace_name']}")
        print(f"  - Compute: {config['compute_name']} ({config['compute_size']})")
    except ValueError as e:
        print(f"❌ Error: {e}")

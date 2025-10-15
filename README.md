# Azure AutoML - Mobile Price Classification

Proyecto de clasificación de precios de teléfonos móviles usando Azure AutoML y Python SDK v2.

## 📋 Descripción

Este proyecto utiliza Azure AutoML para predecir el rango de precios de teléfonos móviles basándose en sus características técnicas. El objetivo es ayudar a una compañía que desea lanzar una nueva marca de teléfonos a estimar precios de venta competitivos.

### Problema de Negocio

Una compañía planea lanzar una nueva marca de teléfonos móviles y necesita estimar precios de venta. Para ello, recopila datos de ventas de diferentes marcas en el mercado y utiliza Machine Learning para predecir rangos de precio.

## 🎯 Objetivo

Clasificar teléfonos móviles en diferentes rangos de precio (0, 1, 2, 3) basándose en características como:
- Memoria RAM
- Capacidad de batería
- Resolución de cámara
- Otras especificaciones técnicas

## 📊 Dataset

Dataset de [Kaggle: Mobile Price Classification](https://www.kaggle.com/datasets/iabhishekofficial/mobile-price-classification/data)

**Características principales:**
- **RAM**: Memoria RAM (la variable más correlacionada con el precio)
- Otras características técnicas del dispositivo
- **Variable objetivo**: Rango de precio (0-3, donde 3 es el más caro)

Tamaño del dataset: ~2000 filas, 5 columnas (después de limpieza)

## 🚀 Instalación

### Requisitos previos
- Python 3.8+
- Cuenta de Azure con Azure ML Workspace
- Azure CLI

### Pasos

1. Clona el repositorio:
```bash
git clone https://github.com/tu-usuario/azure-mobile-price-classification.git
cd azure-mobile-price-classification
```

2. Crea entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. Instala dependencias:
```bash
pip install -r requirements.txt
```

4. Configura Azure:
```bash
cp .env.example .env
# Edita .env con tus credenciales
```

## ⚙️ Configuración de Azure

### Infraestructura seleccionada

**Tipo de recurso**: `STANDARD_DS12_V2`
**Número máximo de nodos**: 6

**Justificación**: Con un dataset de ~2000 filas y 5 columnas, no se requiere gran capacidad de procesamiento. Este recurso ofrece un balance óptimo entre costo y rendimiento.

```python
cpu_cluster = AmlCompute(
    name=cpu_compute_target,
    type="amlcompute",
    size="STANDARD_DS12_V2",
    min_instances=0,
    max_instances=6,
    idle_time_before_scale_down=120,
    tier="Dedicated",
)
```

### Parámetros del Job

```python
classification_job.set_limits(
    timeout_minutes=60,           # Tiempo máximo total
    trial_timeout_minutes=20,     # Tiempo por prueba individual
    max_trials=5,                 # Número de intentos
    enable_early_termination=True # Detención temprana si no mejora
)
```

**Justificación**: 
- El timeout de 60 minutos es suficiente para completar todas las pruebas
- 20 minutos por trial permite probar diferentes hiperparámetros
- 5 trials balancean exploración y costo
- Las pruebas reales tomaron 40-50 minutos, dejando margen de seguridad

## 💻 Uso

### 1. Preprocesamiento de datos

```bash
jupyter notebook data-preprocessing.ipynb
```

Este notebook:
- Carga y limpia el dataset
- Analiza correlaciones
- Identifica las 4 variables más relevantes
- Prepara los datos para entrenamiento

### 2. Entrenamiento con AutoML

```bash
jupyter notebook orchestrator.ipynb
```

Ejecuta AutoML que prueba múltiples algoritmos:
- LightGBM
- XGBoostClassifier
- ExtremeRandomTrees
- VotingEnsemble
- StackEnsemble

### 3. Hyperparameter tuning (opcional)

```bash
jupyter notebook orchestrator-hp.ipynb
```

Para ajuste fino de hiperparámetros del mejor modelo.

## 📈 Resultados

### Mejor Modelo: **VotingEnsemble**

Métricas de rendimiento:
- **Accuracy (Precisión)**: 92.125%
- **F1 Score**: Alto
- **AUC**: Excelente capacidad de discriminación

### Hiperparámetros del mejor modelo

```python
{
    'model_explain_run': 'best_run',
    'run_algorithm_000': 'LightGBM;XGBoostClassifier;ExtremeRandomTrees;VotingEnsemble;StackEnsemble',
    'score_000': '0.9168749999999999;0.915;0.8175000000000001;0.92125;0.9193749999999999',
    'automl_best_child_run_id': 'maroon_boot_jb0dh2jnb6_3'
}
```

El modelo utiliza **stacking** (apilamiento) combinando múltiples algoritmos para lograr mejor rendimiento.

## 📁 Estructura del Proyecto

```
azure-mobile-price-classification/
├── data-preprocessing.ipynb      # Limpieza y análisis de datos
├── orchestrator.ipynb            # Pipeline principal de AutoML
├── orchestrator-hp.ipynb         # Hyperparameter tuning
├── .env.example                  # Template de configuración
├── .gitignore                    # Archivos a ignorar
├── requirements.txt              # Dependencias
├── README.md                     # Este archivo
└── LICENSE                       # Licencia MIT
```

## 🔧 Personalización

### Cambiar el compute target

Edita el archivo `.env`:
```env
AZURE_COMPUTE_SIZE=STANDARD_DS13_V2  # Para mayor capacidad
```

### Ajustar parámetros de AutoML

En `orchestrator.ipynb`:
```python
classification_job.set_limits(
    timeout_minutes=120,          # Más tiempo
    max_trials=10,                # Más intentos
    trial_timeout_minutes=30      # Más tiempo por trial
)
```

## 🐛 Solución de Problemas

### Error: Authentication failed
```bash
az login
az account set --subscription "your-subscription-id"
```

### Error: Compute cluster not found
Verifica que el nombre del cluster en `.env` coincida con el configurado en Azure.

### Error: Out of quota
Reduce `max_instances` o solicita aumento de cuota en Azure.

## 📚 Recursos Adicionales

- [Video explicativo del proyecto](https://1drv.ms/v/s!AnYb6RX9jHJcipkI_50IZ4LUvll4xQ?e=1YTh0S)
- [Dataset en Kaggle](https://www.kaggle.com/datasets/iabhishekofficial/mobile-price-classification/data)
- [Azure ML Documentation](https://docs.microsoft.com/en-us/azure/machine-learning/)

## 🤝 Contribuciones

Las contribuciones son bienvenidas! Proceso:
1. Fork el proyecto
2. Crea tu feature branch
3. Commit tus cambios
4. Push al branch
5. Abre un Pull Request

## 📄 Licencia

MIT License - ver [LICENSE](LICENSE)

## ✍️ Autor

**Tu Nombre**
- GitHub: [@tu-usuario](https://github.com/tu-usuario)
- LinkedIn: [tu-perfil](https://linkedin.com/in/tu-perfil)

## 🙏 Agradecimientos

- Kaggle por el dataset
- Azure ML por la plataforma
- Comunidad de Data Science

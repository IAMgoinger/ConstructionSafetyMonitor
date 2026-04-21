# Construction Safety Monitor - Безопасность на стройплощадке

## Система компьютерного зрения для контроля соблюдения техники безопасности на строительных площадках

## Ноутбук на платформе Kaggle: https://www.kaggle.com/code/iamgoinger/constructionsafetymonitor/notebook

## Возможности
- Детекция объектов на видео/изображениях
- Выявление нарушений:
  - Отсутствие каски
  - Отсутствие сигнального жилета
  - (При необходимости список можно расширить)
- Работа полностью через терминал

## Технологии
- Python 3.10+
- YOLOv8 (Ultralytics)
- PyTorch
- OpenCV
- Typer
- Rich

## Установка

- ### Загрузите датасет, сохраните его в папке `css_data` и добавьте в корневую папку проекта
  https://www.kaggle.com/datasets/snehilsanyal/construction-site-safety-image-dataset-roboflow/data

- ### Установите PyTorch с поддержкой GPU
  ```bash
  pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
  ```
- ### Необходимые библиотеки:
  ```bash
  pip install -r requirements.txt
  ```
  
## Обучение модели
```bash
python main.py train-model --data data.yaml
```
- ### Результаты сохраняются в `runs/detect/safety_model/`

## Использование
- ### Модель способна обрабатывать отдельные видео, изображения и папки с данными. Вместо `example` укажите путь до нужного видео\изображения\директории
```bash
python main.py detect example
```
- ### В терминал будут выводиться результаты проверки, например:
```
image 1/1 ConstructionSafety\css_data\valid\images\youtube-540_jpg.rf.b229e14d526db6e53965f59e6146cf15.jpg: 640x640 (no detections), 8.9ms
Speed: 1.8ms preprocess, 8.9ms inference, 0.7ms postprocess per image at shape (1, 3, 640, 640)
```
```
image 1/1 ConstructionSafety\css_data\valid\images\youtube-836_jpg.rf.df6fc9e569e7b6b850ecb75c37781d10.jpg: 640x640 1 Hardhat, 1 NO-Mask, 1 Person, 1 Safety Vest, 1 machinery, 2 vehicles, 9.0ms
Speed: 2.7ms preprocess, 9.0ms inference, 1.1ms postprocess per image at shape (1, 3, 640, 640)
```
```
image 1/1 ConstructionSafety\css_data\valid\images\YouTube_FreeStockFootage_People-wearing-face-mask_Empty-Street_Covid19-D_DbgrvhlGs-720p_mp4-66_jpg.rf.72af13fb1f20520e0d41547037ced88b.jpg: 640x640 4 NO-Hardhats, 1 NO-Mask, 4 NO-Safety Vests, 6 Persons, 8.6ms
Speed: 1.8ms preprocess, 8.6ms inference, 1.7ms postprocess per image at shape (1, 3, 640, 640)
[WARNING] YouTube_FreeStockFootage_People-wearing-face-mask_Empty-Street_Covid19-D_DbgrvhlGs-720p_mp4-66_jpg.rf.72af13fb1f20520e0d41547037ced88b.jpg: NO_HARDHAT
[WARNING] YouTube_FreeStockFootage_People-wearing-face-mask_Empty-Street_Covid19-D_DbgrvhlGs-720p_mp4-66_jpg.rf.72af13fb1f20520e0d41547037ced88b.jpg: NO_VEST
```


## Логика определения нарушений

### Система использует явные классы нарушений:
  - NO-Hardhat (отсутствие каски)
  - NO-Safety Vest (отсутствие сигнального жилета)

### Также модель распознаёт и отмечает другие объекты:
  - Люди
  - Лицевые маски (или их отсутствие)
  - Строительная техника
  - Транспортные средства
  - Дорожные конусы

### Автор - Арсений Дрожжин (IAMgoinger)

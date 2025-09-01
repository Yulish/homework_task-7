# import os
# import django
#
# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NewsPortal.settings')  # Замени на свой, если путь другой
#
# django.setup()
#
# import time
# from News_Portal.tasks import send_notifications
# from NewsPortal.celery import app
#
#
# if __name__ == "__main__":
#     while True:
#         # send_notifications.delay(preview, pk, title, post_type, subscribers)
#         time.sleep(30)  # пауза 30 секунд между отправками

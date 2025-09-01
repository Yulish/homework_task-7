from celery import shared_task
# from django.core.mail import send_mail
from .models import Category, Post
# from django.core.mail import EmailMultiAlternatives
# from django.template.loader import render_to_string
# from django.conf import settings
import datetime
import logging
# from sched import scheduler

from django.conf import settings
# from apscheduler.schedulers.blocking import BlockingScheduler
# from apscheduler.schedulers.background import BackgroundScheduler
# from apscheduler.triggers.cron import CronTrigger
# from django.core.management.base import BaseCommand
# from django_apscheduler.jobstores import DjangoJobStore
# from django_apscheduler.models import DjangoJobExecution
from django.core.mail import EmailMultiAlternatives, send_mail
from django.template.loader import render_to_string
from News_Portal.models import Post, Category


logger = logging.getLogger(__name__)

@shared_task
def my_job():
    today = datetime.datetime.now()
    last_week = today - datetime.timedelta(days=7)
    posts = Post.objects.filter(post_origin__gte=last_week)
    categories = set(posts.values_list('categories__name', flat=True))
    subscribers = set(Category.objects.filter(name__in=categories).values_list('subscribers__email', flat=True))

    html_content = render_to_string(
        'weekly_posts.html',
        {
            'link': settings.SITE_URL,
            'posts': posts,
        }
    )

    msg = EmailMultiAlternatives(
        subject='Новые публикации в ваших подписках за неделю:',
        body='',
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=list(subscribers),
    )
    msg.attach_alternative(html_content, 'text/html')
    msg.send()


@shared_task
def send_notifications(preview, pk, title, post_type, subscribers):
    if post_type == 'news':
        html_content = render_to_string('news/post_created_email.html',
                                        {'text': preview, 'link': f'{settings.SITE_URL}/news/{pk}'})
    else:
        html_content = render_to_string('articles/article_created_email.html',
                                        {'text': preview, 'link': f'{settings.SITE_URL}/articles/{pk}'})

    msg = EmailMultiAlternatives(
        subject=title,
        body='',
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=subscribers,
    )

    msg.attach_alternative(html_content, 'text/html')
    msg.send()

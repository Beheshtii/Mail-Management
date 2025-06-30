from django import template
from jalali_date import datetime2jalali
from datetime import datetime

register = template.Library()

def en_to_fa(text):
    num_map = {'0':'۰', '1':'۱', '2':'۲', '3':'۳', '4':'۴',
               '5':'۵', '6':'۶', '7':'۷', '8':'۸', '9':'۹'}
    return ''.join(num_map.get(c, c) for c in str(text))

@register.filter(name='show_jalali_datetime')
def show_jalali_datetime(value):
    dt = datetime2jalali(value).strftime('%Y/%m/%d - %H:%M')
    return en_to_fa(dt)

@register.filter(name='convert_en_to_fa')
def convert_en_to_fa(value):
    return en_to_fa(value)

@register.filter
def is_today(value):
    return value.date() == datetime.now().date()
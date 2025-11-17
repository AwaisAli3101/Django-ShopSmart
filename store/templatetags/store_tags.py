from django import template
from django.contrib.humanize.templatetags.humanize import intcomma
from store.models import Product

register = template.Library()


@register.filter
def format_price(value):
    """
    Custom filter to format prices with comma separators and 2 decimal places.
    Usage: {{ price|format_price }}
    Example: 1200.5 becomes 1,200.50
    """
    try:
        value = float(value)
        return f"${intcomma(f'{value:.2f}')}"
    except (ValueError, TypeError):
        return value


@register.simple_tag
def total_products():
    """
    Custom template tag to return the total number of products in the store.
    Usage: {% total_products as product_count %}
    """
    return Product.objects.count()


@register.filter
def multiply(value, arg):
    """
    Custom filter to multiply two numbers.
    Usage: {{ value|multiply:arg }}
    """
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0

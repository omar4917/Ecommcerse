from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.simple_tag(takes_context=True)
def currency_price(context, value):
    request = context['request']
    currency = request.session.get('user_currency', 'USD')
    rate = request.session.get('currency_rate', 1.0)
    symbol = request.session.get('currency_symbol', '$')
    
    if currency == 'USD':
        return "" # Don't show secondary price if USD
        
    try:
        price_val = float(value)
        converted_price = price_val * rate
        # Format with commas
        formatted_price = "{:,.2f}".format(converted_price)
        # Bold currency symbol - much larger and maximum weight for visibility
        return mark_safe(f'/ <b style="font-weight:900;font-size:1.4em;">{symbol}</b>{formatted_price}')
    except (ValueError, TypeError):
        return ""

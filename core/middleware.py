from .utils import get_currency_from_ip, get_exchange_rate, get_currency_symbol

class CurrencyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if 'user_currency' not in request.session:
            # Get IP
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                ip = x_forwarded_for.split(',')[0]
            else:
                ip = request.META.get('REMOTE_ADDR')
            
            currency = get_currency_from_ip(ip)
            request.session['user_currency'] = currency
            request.session['currency_rate'] = get_exchange_rate(currency)
            request.session['currency_symbol'] = get_currency_symbol(currency)
        
        response = self.get_response(request)
        return response

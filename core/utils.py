import urllib.request
import json

# Simple cache for demo purposes
CURRENCY_RATES = {
    'USD': 1.0,
    'BDT': 120.0, # Approx rate
    'EUR': 0.92,
    'GBP': 0.78,
    'INR': 83.0,
    'CAD': 1.35
}

CURRENCY_SYMBOLS = {
    'USD': '$',
    'BDT': '৳',
    'EUR': '€',
    'GBP': '£',
    'INR': '₹',
    'CAD': 'C$'
}

def get_currency_from_ip(ip):
    # For local development, default to BDT or a specific one to test
    if ip == '127.0.0.1' or ip.startswith('192.168'):
        return 'BDT' # Default to Bangladesh for testing as requested
        
    try:
        # Use a free API with rate limiting
        url = f'https://ipapi.co/{ip}/currency/'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=3) as response:
            if response.status == 200:
                return response.read().decode('utf-8').strip()
    except:
        pass
    return 'USD'

def get_exchange_rate(currency_code):
    # In production, use an API like logical_finance or openexchangerates
    return CURRENCY_RATES.get(currency_code, 1.0)

def get_currency_symbol(currency_code):
    return CURRENCY_SYMBOLS.get(currency_code, currency_code + ' ')

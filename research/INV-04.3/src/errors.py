from email.utils import parsedate_to_datetime

def transient(code):
    return code in ('timeout','transport','http_429','http_408','http_500','http_502','http_503','http_504')

def delay(raw,seq,now):
    value=(raw or {}).get('retry_after')
    if value:
        if value.isdigit():
            return int(value)
        try:
            return max(0,parsedate_to_datetime(value).timestamp()-now)
        except (ValueError,TypeError,OverflowError):
            pass
    return min(60,2**(seq-1))

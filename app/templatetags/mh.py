from django import template
from .. import content as C

register = template.Library()


@register.filter
def get(d, key):
    return d.get(key) if isinstance(d, dict) else None


@register.filter
def langname(code):
    return C.LANG_SHORT.get(code, code)


@register.filter
def has(seq, item):
    return item in (seq or [])

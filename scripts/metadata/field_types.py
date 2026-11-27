"""Portable field definitions; requiredness is enforced by validation rules."""

def field(kind, **kwargs):
    return dict(type=kind, **kwargs)

def text(length=255, unique=False):
    return field('Text', length=length, unique=unique)

def longtext(length=32768):
    return field('LongTextArea', length=length, visibleLines=4)

def number(default=None):
    return field('Number', precision=9, scale=0, defaultValue=default)

def pick(values, default=None):
    return field('Picklist', values=values.split(), default=default)

def lookup(target, relationship, master=False):
    return field('MasterDetail' if master else 'Lookup', referenceTo=target,
                 relationshipName=relationship)

DATE = field('Date')
TIME = field('DateTime')
BOOL = field('Checkbox', defaultValue='false')

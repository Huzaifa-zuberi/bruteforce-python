class Charset:
    LOWERCASE = "abcdefghijklmnopqrstuvwxyz"
    UPPERCASE = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    DIGITS = "0123456789"
    SPECIAL = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
    ALPHANUMERIC = LOWERCASE + UPPERCASE + DIGITS
    ALL_PRINTABLE = ALPHANUMERIC + SPECIAL + " "
    HEX = "0123456789abcdef"
    BINARY = "01"

    PRESETS = {
        "lower": LOWERCASE,
        "upper": UPPERCASE,
        "digits": DIGITS,
        "special": SPECIAL,
        "alpha": ALPHANUMERIC,
        "all": ALL_PRINTABLE,
        "hex": HEX,
        "binary": BINARY,
    }

    @classmethod
    def resolve(cls, name):
        if name in cls.PRESETS:
            return cls.PRESETS[name]
        return "".join(sorted(set(name)))

    @classmethod
    def build(cls, *types):
        result = ""
        for t in types:
            result += cls.resolve(t)
        return "".join(sorted(set(result)))

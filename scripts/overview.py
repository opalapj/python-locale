import locale


categories = {
    "locale.LC_ALL": locale.LC_ALL,  # 0, combination of all locale settings.
    "locale.LC_COLLATE": locale.LC_COLLATE,  # 1, locale category for sorting strings.
    "locale.LC_CTYPE": locale.LC_CTYPE,  # 2, locale category for the character type functions. The only category changed at startup to set the current locale encoding to the user’s preferred locale encoding.
    "locale.LC_MONETARY": locale.LC_MONETARY,  # 3, locale category for formatting of monetary values.
    "locale.LC_NUMERIC": locale.LC_NUMERIC,  # 4, locale category for formatting numbers.
    "locale.LC_TIME": locale.LC_TIME,  # 5, locale category for the formatting of time.
}


# locale.getlocale(category=LC_CTYPE)
# Returns the current setting for the given locale category as sequence containing language code, encoding.
for cat_name, cat_val in categories.items():
    print(f"{cat_name} -> {cat_val} -> ", end="")
    try:
        print(f"{locale.getlocale(category=cat_val)}")
    except TypeError as e:
        print(e)


# locale.localeconv()
# Returns the database of the local conventions as a dictionary.
for key, value in locale.localeconv().items():
    print(f"{key} -> {repr(value)} : {type(value).__name__}")


# locale.locale_alias
for alias, full_name in locale.locale_alias.items():
    if "pl_" in full_name.lower():
        print(f"{alias} -> {full_name}")


# locale.windows_locale
for alias, full_name in locale.windows_locale.items():
    if "pl_" in full_name.lower():
        print(f"{alias} -> {full_name}")


# locale.getencoding()
# Get the current locale encoding.
# This function is similar to getpreferredencoding(False) except this function ignores the Python UTF-8 Mode.
# On Windows, return the ANSI code page.
locale.getencoding()


# locale.getlocale(category=LC_CTYPE)
# Returns the current setting for the given locale category as sequence containing language code, encoding.
# category may be one of the LC_* values except LC_ALL. It defaults to LC_CTYPE.
# Except for the code 'C', the language code corresponds to RFC 1766.
# language code and encoding may be None if their values cannot be determined.
locale.getlocale()  # Default category=LC_CTYPE, so returned tuple is user’s preferred locale (setting during python preinitialization).
locale.getlocale(category=locale.LC_NUMERIC)
locale.getlocale(
    category=locale.LC_ALL
)  # Invalid statement until all categories are set.


# locale.setlocale(category, locale=None)
# locale may be a string, or an iterable of two strings (language code and encoding).
locale.setlocale(
    category=locale.LC_NUMERIC
)  # If locale is omitted or None, the current setting for category is returned.
locale.setlocale(
    category=locale.LC_NUMERIC, locale=""
)  # An empty string specifies the user’s default settings.
locale.setlocale(category=locale.LC_NUMERIC, locale="C")  # Reset to 'C' locale.

locale.setlocale(category=locale.LC_ALL)
locale.setlocale(
    category=locale.LC_ALL, locale=""
)  # This sets the locale for all categories to the user’s default setting.
locale.setlocale(
    category=locale.LC_ALL, locale="C"
)  # Reset all categories to 'C' locale.

# Few examples:
locale.setlocale(
    category=locale.LC_ALL, locale="pl_PL"
)  # Combo of language code and country code returns normalized locale code with iso encoding.
locale.setlocale(
    category=locale.LC_ALL, locale="pl"
)  # Combo of language code and country code returns normalized locale code with iso encoding.
locale.setlocale(category=locale.LC_ALL, locale="en_GB")
locale.setlocale(category=locale.LC_ALL, locale="en_US")
locale.setlocale(
    category=locale.LC_ALL, locale="polish_poland"
)  # Full name returns non-normalized locale code with code page.
locale.setlocale(category=locale.LC_ALL, locale="english_united kingdom")
locale.setlocale(category=locale.LC_ALL, locale="english_united states")

# Check it out.
locale.getlocale(category=locale.LC_ALL)
locale.localeconv()["int_curr_symbol"]


# locale functions
locale.setlocale(category=locale.LC_COLLATE, locale="pl_PL")
locale.setlocale(category=locale.LC_COLLATE, locale="C")
locale.setlocale(category=locale.LC_NUMERIC, locale="pl_PL")
locale.setlocale(category=locale.LC_NUMERIC, locale="C")
locale.setlocale(category=locale.LC_MONETARY, locale="pl_PL")
locale.setlocale(category=locale.LC_MONETARY, locale="C")


# locale.strcoll(string1, string2)
# Compares two strings according to the current LC_COLLATE setting.
locale.strcoll("ćma", "smok")


# locale.strxfrm(string)
locale.strxfrm("ćma")
locale.strxfrm("smok")
sorted(["ćma", "smok"])
sorted(["ćma", "smok"], key=locale.strxfrm)


# locale.format_string(format, val, grouping=False, monetary=False)
locale.format_string("%f", 12345.67890)
locale.format_string("%f", 12345.67890, grouping=True)
locale.format_string("%f", 12345.67890, grouping=True, monetary=True)


# locale.currency(val, symbol=True, grouping=False, international=False)
locale.currency(12345.67890)
locale.currency(12345.67890, symbol=False, grouping=False, international=False)
locale.currency(12345.67890, symbol=True, grouping=True, international=True)


# locale.str(float)
locale.str(0.5)


# locale.delocalize(string)
locale.delocalize("12\xa0345,678900")
float(locale.delocalize("12\xa0345,678900"))


# locale.localize(string, grouping=False, monetary=False)
locale.localize("12345.678900")
locale.localize("12345.678900", grouping=True)


# locale.atof(string, func=float)
locale.atof("12\xa0345,678900")


# locale.atoi(string)
locale.atoi("12\xa0345")

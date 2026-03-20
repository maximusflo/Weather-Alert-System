

def define_tornado(headline, description):
    headline = headline.lower()
    description = description.lower()

    if 'tornado emergency' in headline or 'tornado emergency' in description:
        return 'TORNADO EMERGENCY'
    elif 'particularly dangerous situation' in headline or 'particularly dangerous situation' in description:
        return 'PDS'
    elif 'radar indicated rotation' in headline or 'radar indicated rotation' in description:
        return 'Radar Indicated'
    elif 'confirmed' in headline or 'confirmed' in description or 'observed' in headline or 'observed' in description:
        return 'Observed'
    else:
        return 'Radar Indicated'
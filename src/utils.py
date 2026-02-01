# A small subset of Dutch cities for heuristic matching. 
# In a real app, this should be a larger external file.
DUTCH_CITIES = {
    "AMSTERDAM", "ROTTERDAM", "DEN HAAG", "UTRECHT", "EINDHOVEN", "TILBURG", "GRONINGEN", "ALMERE", "BREDA",
    "NIJMEGEN", "ENSCHEDE", "APELDOORN", "HAARLEM", "ARNHEM", "ZAANSTAD", "AMERSFOORT", "HAARLEMMERMEER",
    "'S-HERTOGENBOSCH", "ZOETERMEER", "ZWOLLE", "MAASTRICHT", "LEIDEN", "DORDRECHT", "EDE", "EMMEN", "WESTLAND",
    "VENLO", "DELFT", "DEVENTER", "LEEUWARDEN", "ALKMAAR", "SITTARD-GELEEN", "HELMOND", "HEERLEN", "HILVERSUM",
    "OSS", "AMSTELVEEN", "SÚDWEST-FRYSLÂN", "HENGELO", "PURMEREND", "ROOSENDAAL", "SCHIEDAM", "LELYSTAD",
    "ALPHEN AAN DEN RIJN", "GOUDA", "VLAARDINGEN", "HOORN", "VELSEN", "BERGEN OP ZOOM", "ASSEN", "CAPELLE AAN DEN IJSSEL",
    "VEENENDAAL", "NIEUWEGEIN", "ZEIST", "HARDENBERG", "DEN HELDER", "DOETINCHEM", "TERNEUZEN", "HOOGEVEEN",
    "KAMPEN", "WOERDEN", "HEERENVEEN", "SOEST", "WEERT", "HOUTEN", "GOOISE MEREN", "UTRECHTSE HEUVELRUG",
    "MIDDELBURG", "WAALWIJK", "BARENDRECHT", "ZWIJNDRECHT", "KERKRADE", "LANSINGERLAND", "STICHTSE VECHT", "ZEVENAAR",
    "OVERBETUWE", "DE BILTM", "RIDDERKERK", "RIJSWIJK", "TIEL", "GORINCHEM", "HARDERWIJK", "DRONTEN", "ZUTPHEN",
    "PIJNACKER-NOOTDORP", "VEGHEL", "VUGHT", "IJSSELSTEIN", "HEEMSKERK", "OSTERHOUT", "BAARN", "BEEK"
}

def extract_city_heuristic(text: str) -> str:
    # Normalize text
    upper_text = text.upper()
    # Check for exact matches in the set
    # This is O(N*M) where N is words and M is cities if not careful, but set lookup is O(1).
    # We iterate over words in the message.
    
    # Remove common punctuation
    clean_text = upper_text.replace(":", " ").replace(",", " ").replace(".", " ")
    words = clean_text.split()
    
    found_cities = []
    
    # Check single words
    for word in words:
        if word in DUTCH_CITIES:
            found_cities.append(word)
            
    # Also check for multi-word cities if we wanted to be fancy (e.g. Den Haag), 
    # but for now let's stick to simple logic or manual checks for big ones.
    if "DEN HAAG" in upper_text or "'S GRAVENHAGE" in upper_text or "SGRAVH" in upper_text:
        return "DEN HAAG"
    if "DEN HELDER" in upper_text:
        return "DEN HELDER"
    if "ROTTDM" in upper_text:
        return "ROTTERDAM"

    if found_cities:
        # Return the last one found as it's often at the end of the message? 
        # Or the first? P2000 often puts address at start or end.
        # Example: "A1 AMBU ... Rotterdam ..." -> Rotterdam.
        return found_cities[0].title()
        
    return None

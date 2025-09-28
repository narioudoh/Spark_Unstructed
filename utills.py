import re
import json
from moviepy import VideoFileClip


file_content = open("file_path", 'r').read()
parsed = json.loads(file_content)
# class JsonExtractor:

def __init__(self, file_path: str):
    self.file_path = file_path
    self.data = self._load_data()

def get_filename(file_content):
    file_content= file_content.strip()
    position =file_content.split('\n')[0]
    yield position

def get_id(file_content):
    try:
        id = re.search('(id:)\s+(\d+)' , file_content)
        id= id.group()if id else None
        yield id
        
    except Exception as e:
        raise ValueError(f"Error getting the ID : {e}😅")

def get_species(file_content):
    try:
        species = re.search('(species:)\s*' , file_content)
        species= species.group()if species else None
        yield species
        
    except Exception as e:
        raise ValueError(f"Error getting the Species : {e}😅")

def get_scientificName(file_content):
    try:
        scientificName = re.search('(scientificName:)\s*' , file_content)
        scientificName= scientificName.group()if scientificName else None
        yield scientificName
        
    except Exception as e:
        raise ValueError(f"Error getting the appropriate Scientific Name : {e}😅")

def get_habitat(file_content):
    try:
        habitat = re.search('(habitat:)\s*' , file_content)
        habitat= habitat.group(2)if habitat else None
        yield habitat
        
    except Exception as e:
        raise ValueError(f"Error getting the Habitat : {e}😅"   )

def get_diet(file_content):
    try:
        diet = re.search('(diet:)\s*' , file_content)
        diet= diet.group(2)if diet else None
        yield diet

    except Exception as e:
        raise ValueError(f"Error getting the Diet : {e}😅")

def get_status(file_content):
    pass
def get_lifespan(file_content):
    try:
        wild = re.search('"wild"\s*:\s*(\d+)', file_content).group(1)
        captivity = re.search('"captivity"\s*:\s*(\d+)', file_content).group(1)
        yield wild, captivity

    except Exception as e:
        raise ValueError(f"Error getting the Lifespan : {e}😅")

def get_weight(file_content):
    try:
        weight_min = re.search('"min"\s*:\s*(\d+)', file_content).group(1)
        weight_max = re.search('"max"\s*:\s*(\d+)', file_content).group(1)
        weight_unit = re.search('"unit"\s*:\s*"([^"]+)"', file_content).group(1)
        yield weight_min, weight_max, weight_unit

    except Exception as e:
        raise ValueError(f"Error getting the Weight : {e}😅"    )

def get_conservation_status(file_content):
    try:
        status = re.search('"conservationStatus"\s*:\s*"([^"]+)"' , file_content)
        status= status.group(1)if status else None
        yield status

    except Exception as e:
        raise ValueError(f"Error getting the Status : {e}😅"    )


# class TextExtractor:

def __init__(self, file_path: str):
    self.file_path = file_path
    self.data = self._load_data()

def get_filename(file_content):
    file_content= file_content.strip()
    position =file_content.split('\n')[0]
    yield position

def extract_section(text, start, end):
    """Extract a section of text between two headings"""
    pattern = rf"{start}(.*?)(?={end})"
    match = re.search(pattern, text, re.S)
    return match.group(1).strip() if match else ""

def get_id(file_content):
    file_content= file_content.strip()
    id = re.search('(id:)\s+(\d+)' , file_content)
    id= id.group()if id else None
    yield id

def get_venomous(file_content):
    section = extract_section(file_content, "MOST LETHAL VENOMOUS ANIMALS:", "DEADLIEST POISONOUS ANIMALS:")
    animals = re.findall(
        r"\d+\.\s*(.*?)\n\s*-\s*Location:\s*(.*?)\n\s*(?:- Venom type:|.*venomous spider.*)\s*(.*?)\n(.*?)(?=\n\d+\.|\Z)",
        section, re.S
    )
    for animal in animals:
        yield {
            "name": animal[0],
            "location": animal[1],
            "venom_type": animal[2],
            "description": animal[3]
        }

def get_poisonous(file_content):
    section = extract_section(file_content, "DEADLIEST POISONOUS ANIMALS:", "FASCINATING FACTS:")
    animals = re.findall(
    r"\d+\.\s*(.*?)\n\s*-\s*Location:\s*(.*?)\n\s*(?:- Poison type:|Contains.*|.*tetrodotoxin.*)\s*(.*?)\n(.*?)(?=\n\d+\.|\Z)",
    section, re.S
)
    return [{"name": a[0].strip(), "location": a[1].strip(), "poison_type": a[2].strip(), "notes": a[3].strip()} for a in animals]

def get_facts(file_content):
    section = extract_section(file_content, "FASCINATING FACTS:", "SAFETY TIPS:")
    facts = re.findall(r"\d+\.\s*(.*?)\n\s*-\s*(.*?)(?=\n\d+\.|\Z)", section, re.S)
    return [{"topic": f[0].strip(), "detail": f[1].strip()} for f in facts]

def get_safety_tips(file_content):
    section = extract_section(file_content, "SAFETY TIPS:", "EMERGENCY RESPONSE:")
    tips = re.findall(r"\d+\.\s*(.*?)\n\s*-\s*(.*?)(?=\n\d+\.|\Z)", section, re.S)
    return [{"environment": t[0].strip(), "tips": t[1].strip()} for t in tips]


def get_em_response(file_content):
    section =extract_section(file_content, "EMERGENCY RESPONSE:", "CONCLUSION:")
    responses= re.findall(r"\d+\.\s*(.*?)\n\s*-\s*(.*?)(?=\n\d+\.|\Z)", section, re.S)
    return [{"situation": r[0].strip(), "response": r[1].strip()} for r in responses]

class VideoExtractor():

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.data = self._load_data()
    
    def parse_video_moviepy(file_path):
        clip = VideoFileClip(file_path)
        
        # Extract metadata
        metadata = {
            'duration': clip.duration,
            'fps': clip.fps,
            'size': clip.size,
            'audio': clip.audio is not None
        }
        
        # Extract audio if present
        if clip.audio:
            audio_path = "temp_audio.wav"
            clip.audio.write_audiofile(audio_path, verbose=False, logger=None)
            # You can then process the audio separately
        
        # Extract frame at specific times
        times = [0, clip.duration/2, clip.duration-1]  # Start, middle, end
        frames = [clip.get_frame(t) for t in times if t >= 0]
        
        clip.close()
        
        return metadata, frames
    
VideoExtractor()

class AudioExtractor():
    pass
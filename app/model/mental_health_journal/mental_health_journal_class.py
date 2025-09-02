from dataclasses import asdict, dataclass
from datetime import datetime

@dataclass
class mental_health_journal_Record:
    
    date: str
    energy_level : int
    stress_level : int
    reason : str

    def to_dict(self):
     
        return asdict(self)

    def get_date_obj(self):
      
        return datetime.strptime(self.date, "%Y-%m-%d").date()
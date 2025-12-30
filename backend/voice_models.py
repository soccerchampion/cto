from dataclasses import dataclass
from typing import List, Dict


@dataclass
class VoiceModel:
    name: str
    display_name: str
    language: str
    quality: str
    gender: str
    age: str
    description: str

    def __str__(self):
        return f"{self.display_name} ({self.quality}, {self.gender}, {self.age})"


class VoiceModelManager:
    def __init__(self):
        self.models = self._initialize_models()

    def _initialize_models(self) -> List[VoiceModel]:
        return [
            VoiceModel(
                name="en_US-lessac-medium",
                display_name="Lessac (US English)",
                language="en_US",
                quality="medium",
                gender="female",
                age="adult",
                description="Clear, professional voice suitable for narration"
            ),
            VoiceModel(
                name="en_US-amy-medium",
                display_name="Amy (US English)",
                language="en_US",
                quality="medium",
                gender="female",
                age="adult",
                description="Natural, friendly voice"
            ),
            VoiceModel(
                name="en_US-libritts-high",
                display_name="LibriTTS (US English High)",
                language="en_US",
                quality="high",
                gender="mixed",
                age="adult",
                description="High quality voice from LibriTTS dataset"
            ),
            VoiceModel(
                name="en_US-ryan-high",
                display_name="Ryan (US English)",
                language="en_US",
                quality="high",
                gender="male",
                age="adult",
                description="Clear male voice for professional narration"
            ),
            VoiceModel(
                name="en_US-joe-medium",
                display_name="Joe (US English)",
                language="en_US",
                quality="medium",
                gender="male",
                age="adult",
                description="Natural male voice"
            ),
            VoiceModel(
                name="en_GB-alan-medium",
                display_name="Alan (British English)",
                language="en_GB",
                quality="medium",
                gender="male",
                age="adult",
                description="British accent male voice"
            ),
            VoiceModel(
                name="en_GB-jenny_dioco-medium",
                display_name="Jenny (British English)",
                language="en_GB",
                quality="medium",
                gender="female",
                age="adult",
                description="British accent female voice"
            ),
        ]

    def get_all_models(self) -> List[VoiceModel]:
        return self.models

    def get_model_by_name(self, name: str) -> VoiceModel:
        for model in self.models:
            if model.name == name:
                return model
        return self.models[0]

    def get_models_by_quality(self, quality: str) -> List[VoiceModel]:
        return [m for m in self.models if m.quality == quality]

    def get_models_by_gender(self, gender: str) -> List[VoiceModel]:
        return [m for m in self.models if m.gender == gender]

    def get_model_names(self) -> List[str]:
        return [model.display_name for model in self.models]

    def get_model_name_mapping(self) -> Dict[str, str]:
        return {model.display_name: model.name for model in self.models}

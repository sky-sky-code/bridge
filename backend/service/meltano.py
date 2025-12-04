import datetime

from config import MELTANO_DIR
from ruamel.yaml import YAML
from ruamel.yaml.comments import CommentedMap


class MeltanoYAMLManager:
    """
    Класс Meltano инкапулисрует логику добавляения, удаления, обвновления данных в файл meltano.yaml
    """

    def __init__(self):
        self.meltano_file = MELTANO_DIR / 'meltano.yml'
        self.yaml = YAML()
        self.yaml.indent(mapping=2, sequence=4, offset=2)
        self.yaml.preserve_quotes = True
        self.yaml.width = 120  # Ширина строки

    def load_yaml(self):
        with open(self.meltano_file, 'r') as f:
            return self.yaml.load(f)

    def dump_yaml(self, data):
        with open(MELTANO_DIR / 'meltano.yml', 'w') as f:
            self.yaml.dump(data, f)

    def add_extractors(self, name, inherit_from, config, select=None):
        data = self.load_yaml()

        new_extractor = CommentedMap()
        new_extractor['name'] = name
        new_extractor['inherit_from'] = inherit_from

        new_extractor['config'] = config
        new_extractor['select'] = select
        # Select
        if select:
            new_extractor['select'] = select
        data['plugins']['extractors'].append(new_extractor)
        self.dump_yaml(data)

    def add_loaders(self, name, inherit_from, config, select=None):
        data = self.load_yaml()

        new_loader = CommentedMap()
        new_loader['name'] = name
        new_loader['inherit_from'] = inherit_from

        new_loader['config'] = config
        new_loader['select'] = select
        data['plugins']['loaders'].append(new_loader)
        self.dump_yaml(data)

    def add_schedules(self, name_extractor, name_loader, interval):
        data = self.load_yaml()

        new_schedule = CommentedMap()
        new_schedule['name'] = f"{name_extractor}-{name_loader}"
        new_schedule['interval'] = "* * * * *"
        new_schedule['extractor'] = name_extractor
        new_schedule['loader'] = name_loader
        new_schedule['transform'] = 'skip'
        new_schedule['start'] = datetime.datetime(2000, 1, 1, 0, 0, 0)

        if data.get('schedules') is None:
            data['schedules'] = []

        data['schedules'].append(new_schedule)
        self.dump_yaml(data)

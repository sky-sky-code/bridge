from config import MELTANO_DIR
import yaml


class MeltanoFile:
    """
    Класс Meltano инкапулисрует логику добавляения, удаления, обвновления данных в файл meltano.yaml
    """

    path_file = MELTANO_DIR / 'meltano.yaml'

    @classmethod
    def add_tap(cls, name, inherit_from, config, select):
        with open(cls.path_file, 'r') as f:
            data = yaml.safe_load(f)
        data['plugins']['extractors'].append({
            'name': name,
            'inherit_from': inherit_from,
            'config': config,
            'select': select,
        })

        with open(cls.path_file, 'w') as f:
            yaml.dump(data, f)

    @classmethod
    def add_target(cls, name, inherit_from, config, select):
        pass

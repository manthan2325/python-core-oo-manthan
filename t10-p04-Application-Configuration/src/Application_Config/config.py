"""Load and serialize application configuration."""

import json
import logging
from dataclasses import asdict, dataclass, field, fields, replace
from typing import Any, Mapping, Self

logger = logging.getLogger(__name__)


@dataclass
class Config:
    host: str = "localhost"
    port: int = 8080
    debug: bool = False
    tags: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Self:
        known_keys = {
            config_field.name for config_field in fields(cls) if config_field.init
        }
        unknown_keys = sorted(data.keys() - known_keys)
        if unknown_keys:
            logger.warning("ignoring unknown config keys: %s", ", ".join(unknown_keys))
        return cls(**{key: value for key, value in data.items() if key in known_keys})

    def to_json(self) -> str:
        return json.dumps(asdict(self))


if __name__ == "__main__":
    logging.basicConfig(format="%(levelname)s: %(message)s")
    config = Config.from_dict(
        json.loads('{"host": "prod.db", "port": 5432, "extra": 1}')
    )
    print(config)
    print(replace(config, debug=True).debug)

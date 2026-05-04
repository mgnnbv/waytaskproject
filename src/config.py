from pydantic_settings import BaseSettings, SettingsConfigDict


class DBSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    db_user: str
    db_password: str
    db_name: str
    db_host: str
    db_port: int
    db_url: str

    @property
    def url(self):
        return self.db_url
    


settings_db = DBSettings()


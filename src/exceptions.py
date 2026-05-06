class ModelNotFoundError(Exception):
    message: str = "Model not found :)"


class TaskNotFoundError(ModelNotFoundError):
    message: str = "Task not found :("


class ProjectNotFoundError(ModelNotFoundError):
    message: str = "Project not found :|"


class ModelAlreadyExistsError(Exception):
    message: str = "Model already exists :)"


class TaskAlreadyExistsError(ModelAlreadyExistsError):
    message: str = "Task already exists :)"
    
class ProjectAlreadyExistsError(ModelAlreadyExistsError):
    message: str = 'Model already exists :/'
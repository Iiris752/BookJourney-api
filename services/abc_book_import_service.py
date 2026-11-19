import abc

import models
from dtos.import_book import ImportBookReq


class ABCBookImportService(abc.ABC):

    @abc.abstractmethod
    def import_book(
        self,
        req: ImportBookReq,
    ) -> models.Book:

        raise NotImplementedError()
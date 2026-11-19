import abc

from dtos.book_search import (BookSearchDto)

class ABCBookSearchService(abc.ABC):

    @abc.abstractmethod
    def search(
        self,
        query: str,
    ) -> list[BookSearchDto]:
        raise NotImplementedError()

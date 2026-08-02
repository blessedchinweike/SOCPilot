from abc import ABC, abstractmethod


class BaseProvider(ABC):

    provider_name = "Unknown"

    @abstractmethod
    def supports(self, indicator_type: str) -> bool:
        """
        Returns True if this provider
        supports the IOC type.
        """
        pass

    @abstractmethod
    def lookup(self, indicator: str) -> dict:
        """
        Lookup an IOC and return a
        standardized response.
        """
        pass
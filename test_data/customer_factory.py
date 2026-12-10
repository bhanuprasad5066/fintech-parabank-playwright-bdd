"""Faker-backed generation of unique ParaBank registration data."""

from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4

from faker import Faker


@dataclass(frozen=True, slots=True)
class CustomerRegistrationData:
    first_name: str
    last_name: str
    street: str
    city: str
    state: str
    zip_code: str
    phone: str
    ssn: str
    username: str
    password: str

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


class CustomerDataFactory:
    """Create realistic, unique, non-production customer test data."""

    def __init__(self, locale: str = "en_US") -> None:
        self._faker = Faker(locale)

    def create_customer(self) -> CustomerRegistrationData:
        suffix = uuid4().hex[:12]
        return CustomerRegistrationData(
            first_name=self._faker.first_name(),
            last_name=self._faker.last_name(),
            street=self._faker.street_address(),
            city=self._faker.city(),
            state=self._faker.state_abbr(),
            zip_code=self._faker.postcode(),
            phone=self._faker.numerify("###-###-####"),
            ssn=self._faker.numerify("###-##-####"),
            username=f"qa_{suffix}",
            password=f"Qa!{uuid4().hex[:14]}9",
        )

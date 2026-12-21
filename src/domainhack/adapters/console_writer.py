import sys
from typing import override

from domainhack.adapters._stderr import write_stderr
from domainhack.domain.entities import Availability, DomainCheckResult, DomainHack
from domainhack.ports.result_writer import ResultWriter


class ConsoleResultWriter(ResultWriter):
    """Writes domain check results to the console.

    Results (AVAILABLE, and TAKEN with ``show_taken``) go to stdout, so the
    output can be piped; ERROR lines are diagnostics and go to stderr. TAKEN
    names in redemption or pending delete ("dropping") are printed with their
    status and expiry date, and ``show_dropping`` prints them even without
    ``show_taken``. Other TAKEN names print with whatever registration
    details are known: ``TAKEN:     sumanda.com (since 2015-11-12, expires
    2026-11-12, parked: domainrecover)``, plus ``for sale: ...`` when the
    holder publishes a ``_for-sale`` record (seen with ``--confirm-dns``).
    An AVAILABLE name that DNS shows as
    delegated (``dns_conflict``, see ``--confirm-dns``) prints as
    ``AVAILABLE?`` with a warning instead. The run summary is printed by the
    CLI, from the use case's
    ``CheckSummary``.
    """

    def __init__(
        self, show_taken: bool = False, show_errors: bool = True, show_dropping: bool = False
    ) -> None:
        self._show_taken = show_taken
        self._show_errors = show_errors
        self._show_dropping = show_dropping

    @override
    def write_result(self, result: DomainCheckResult) -> None:
        match result.availability:
            case Availability.AVAILABLE:
                if result.dns_conflict:
                    print(
                        f"  AVAILABLE? {_name(result.domain)} -- registry says free "
                        "but DNS has NS records"
                    )
                else:
                    print(f"  AVAILABLE: {_name(result.domain)} (word: {result.domain.word!r})")
            case Availability.TAKEN:
                if result.is_dropping:
                    if self._show_taken or self._show_dropping:
                        print(f"  TAKEN ({_dropping_detail(result)}): {_name(result.domain)}")
                elif self._show_taken:
                    print(f"  TAKEN:     {_name(result.domain)}{_taken_detail(result)}")
            case Availability.ERROR:
                if self._show_errors:
                    write_stderr(f"  ERROR:     {_name(result.domain)} -- {result.error_message}")

    @override
    def flush(self) -> None:
        sys.stdout.flush()


def _dropping_detail(result: DomainCheckResult) -> str:
    """``dropping: pending delete, expires 2026-11-02`` (the date only when known)."""
    detail = f"dropping: {', '.join(result.dropping_statuses)}"
    if result.expires_at is not None:
        detail += f", expires {result.expires_at.date().isoformat()}"
    return detail


def _taken_detail(result: DomainCheckResult) -> str:
    """`` (since 2015-11-12, expires 2026-11-12, parked: domainrecover)``, known parts only."""
    parts = []
    if result.registered_at is not None:
        parts.append(f"since {result.registered_at.date().isoformat()}")
    if result.expires_at is not None:
        parts.append(f"expires {result.expires_at.date().isoformat()}")
    if result.parked_hint:
        parts.append(f"parked: {result.parked_hint}")
    if result.dns is not None and result.dns.for_sale:
        parts.append(f"for sale: {result.dns.for_sale}")
    return f" ({', '.join(parts)})" if parts else ""


def _name(domain: DomainHack) -> str:
    """The name as written, plus the queried A-label for IDNs: ``ñandú.de (xn--and-6ma2c.de)``."""
    return f"{domain.display} ({domain.fqdn})" if domain.is_idn else domain.fqdn

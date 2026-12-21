"""Home Assistant Repairs fix flow for PENNY."""

from __future__ import annotations

from typing import Any

from homeassistant.components.repairs import RepairsFlow, RepairsFlowResult
from homeassistant.core import HomeAssistant
from homeassistant.helpers import issue_registry as ir

from .const import DOMAIN, ISSUE_ID_AUTH


class PennyAuthExpiredRepairFlow(RepairsFlow):
    """Actionable fix flow for expired PENNY authentication."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> RepairsFlowResult:
        """Show remediation menu."""
        return self.async_show_menu(
            step_id="init",
            menu_options=["reauth", "retry", "dismiss"],
        )

    async def async_step_reauth(
        self, user_input: dict[str, Any] | None = None
    ) -> RepairsFlowResult:
        """Start native config-entry re-authentication."""
        entry_id = str((self.data or {}).get("entry_id", ""))
        entry = self.hass.config_entries.async_get_entry(entry_id) if entry_id else None
        if entry is not None and hasattr(entry, "async_start_reauth"):
            entry.async_start_reauth(self.hass)
            return self.async_create_entry(data={})
        if user_input is not None:
            return self.async_create_entry(data={})
        return self.async_show_form(step_id="reauth", data_schema=None)

    async def async_step_retry(
        self, user_input: dict[str, Any] | None = None
    ) -> RepairsFlowResult:
        """Reload the entry and clear the repair issue."""
        entry_id = str((self.data or {}).get("entry_id", ""))
        if entry_id:
            await self.hass.config_entries.async_reload(entry_id)
        ir.async_delete_issue(self.hass, DOMAIN, self.issue_id or ISSUE_ID_AUTH)
        return self.async_create_entry(data={})

    async def async_step_dismiss(
        self, user_input: dict[str, Any] | None = None
    ) -> RepairsFlowResult:
        """Dismiss the repair issue."""
        ir.async_delete_issue(self.hass, DOMAIN, self.issue_id or ISSUE_ID_AUTH)
        return self.async_create_entry(data={})


async def async_create_fix_flow(
    hass: HomeAssistant, issue_id: str, data: dict[str, Any] | None
) -> RepairsFlow:
    """Create fix flow for PENNY repair issues."""
    del hass, issue_id, data
    return PennyAuthExpiredRepairFlow()

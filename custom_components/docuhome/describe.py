"""Turn automation and script configs into plain sentences.

Only the most common building blocks get a full sentence. Everything else
falls back to a short, honest "of type X" sentence, so nothing is hidden and
nothing is invented.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any

NameFn = Callable[[str], str]

_T: dict[str, dict[str, str]] = {
    "de": {
        "and": "und",
        "or": "oder",
        "state_to_from": "{e} wechselt von „{f}“ zu „{t}“",
        "state_to": "{e} wechselt zu „{t}“",
        "state_from": "{e} verlässt „{f}“",
        "state_any": "{e} ändert sich",
        "state_attr": "Attribut „{a}“ von {e} ändert sich",
        "for": " (mindestens {d})",
        "above_below": "{e} liegt zwischen {a} und {b}",
        "above": "{e} steigt über {a}",
        "below": "{e} fällt unter {b}",
        "time": "um {t} Uhr",
        "time_pattern": "regelmäßig ({p})",
        "sun": "bei {ev}",
        "sunrise": "Sonnenaufgang",
        "sunset": "Sonnenuntergang",
        "offset": " (Versatz {o})",
        "ha_start": "beim Start von Home Assistant",
        "ha_stop": "beim Beenden von Home Assistant",
        "event": "bei Ereignis „{ev}“",
        "template": "wenn eine Vorlage wahr wird",
        "device": "Geräte-Auslöser „{t}“ von {d}",
        "zone": "{e} {ev} Zone {z}",
        "enter": "betritt",
        "leave": "verlässt",
        "mqtt": "bei MQTT-Nachricht auf „{t}“",
        "webhook": "bei einem Webhook-Aufruf",
        "calendar": "bei {ev} eines Termins in {e}",
        "cal_start": "Beginn",
        "cal_end": "Ende",
        "tag": "wenn ein NFC-Tag gescannt wird",
        "conversation": "bei Sprachbefehl „{c}“",
        "generic_trigger": "Auslöser vom Typ „{p}“",
        "cond_state": "{e} ist „{s}“",
        "cond_between": "{e} liegt zwischen {a} und {b}",
        "cond_above": "{e} liegt über {a}",
        "cond_below": "{e} liegt unter {b}",
        "cond_time": "{t}",
        "cond_after": "nach {a}",
        "cond_before": "vor {b}",
        "cond_weekday": "nur an {d}",
        "cond_sun": "Sonne: {t}",
        "cond_template": "eine Vorlage ist wahr",
        "cond_not": "nicht ({c})",
        "cond_zone": "{e} ist in Zone {z}",
        "generic_condition": "Bedingung vom Typ „{p}“",
        "act_service": "Aktion „{s}“",
        "act_target": " für {t}",
        "act_delay": "warte {d}",
        "act_wait_template": "warte, bis eine Vorlage wahr ist",
        "act_wait_trigger": "warte auf einen Auslöser",
        "act_scene": "aktiviere Szene {s}",
        "act_event": "sende Ereignis „{e}“",
        "act_choose": "wähle je nach Lage eine von {n} Möglichkeiten",
        "act_if": "wenn {c}, dann {t}",
        "act_else": ", sonst {e}",
        "act_repeat": "wiederhole {n}",
        "act_repeat_count": "{c}-mal",
        "act_repeat_loop": "mehrfach",
        "act_parallel": "führe {n} Schritte gleichzeitig aus",
        "act_sequence": "führe {n} Schritte aus",
        "act_stop": "stoppe ({r})",
        "act_variables": "setze Variablen",
        "act_condition": "prüfe: {c}",
        "act_device": "Geräte-Aktion „{t}“ für {d}",
        "act_notify": "sende Benachrichtigung",
        "generic_action": "Schritt vom Typ „{p}“",
        "nothing": "–",
        "steps": "{n} Schritte",
        "weekdays": "mon:Mo,tue:Di,wed:Mi,thu:Do,fri:Fr,sat:Sa,sun:So",
        "blueprint": "Basiert auf dem Blueprint „{b}“.",
    },
    "en": {
        "and": "and",
        "or": "or",
        "state_to_from": "{e} changes from “{f}” to “{t}”",
        "state_to": "{e} changes to “{t}”",
        "state_from": "{e} leaves “{f}”",
        "state_any": "{e} changes",
        "state_attr": "attribute “{a}” of {e} changes",
        "for": " (for at least {d})",
        "above_below": "{e} is between {a} and {b}",
        "above": "{e} rises above {a}",
        "below": "{e} drops below {b}",
        "time": "at {t}",
        "time_pattern": "periodically ({p})",
        "sun": "at {ev}",
        "sunrise": "sunrise",
        "sunset": "sunset",
        "offset": " (offset {o})",
        "ha_start": "when Home Assistant starts",
        "ha_stop": "when Home Assistant stops",
        "event": "on event “{ev}”",
        "template": "when a template becomes true",
        "device": "device trigger “{t}” of {d}",
        "zone": "{e} {ev} zone {z}",
        "enter": "enters",
        "leave": "leaves",
        "mqtt": "on MQTT message on “{t}”",
        "webhook": "on a webhook call",
        "calendar": "at the {ev} of an event in {e}",
        "cal_start": "start",
        "cal_end": "end",
        "tag": "when an NFC tag is scanned",
        "conversation": "on voice command “{c}”",
        "generic_trigger": "trigger of type “{p}”",
        "cond_state": "{e} is “{s}”",
        "cond_between": "{e} is between {a} and {b}",
        "cond_above": "{e} is above {a}",
        "cond_below": "{e} is below {b}",
        "cond_time": "{t}",
        "cond_after": "after {a}",
        "cond_before": "before {b}",
        "cond_weekday": "only on {d}",
        "cond_sun": "sun: {t}",
        "cond_template": "a template is true",
        "cond_not": "not ({c})",
        "cond_zone": "{e} is in zone {z}",
        "generic_condition": "condition of type “{p}”",
        "act_service": "action “{s}”",
        "act_target": " on {t}",
        "act_delay": "wait {d}",
        "act_wait_template": "wait until a template is true",
        "act_wait_trigger": "wait for a trigger",
        "act_scene": "activate scene {s}",
        "act_event": "fire event “{e}”",
        "act_choose": "pick one of {n} options depending on the situation",
        "act_if": "if {c}, then {t}",
        "act_else": ", otherwise {e}",
        "act_repeat": "repeat {n}",
        "act_repeat_count": "{c} times",
        "act_repeat_loop": "several times",
        "act_parallel": "run {n} steps at the same time",
        "act_sequence": "run {n} steps",
        "act_stop": "stop ({r})",
        "act_variables": "set variables",
        "act_condition": "check: {c}",
        "act_device": "device action “{t}” on {d}",
        "act_notify": "send a notification",
        "generic_action": "step of type “{p}”",
        "nothing": "–",
        "steps": "{n} steps",
        "weekdays": "mon:Mon,tue:Tue,wed:Wed,thu:Thu,fri:Fri,sat:Sat,sun:Sun",
        "blueprint": "Based on the blueprint “{b}”.",
    },
}


def _as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def _fmt_duration(value: Any) -> str:
    """Format HA duration values (dict, string or seconds)."""
    if isinstance(value, dict):
        parts = []
        for key, unit in (("days", "d"), ("hours", "h"), ("minutes", "min"), ("seconds", "s")):
            if value.get(key):
                parts.append(f"{value[key]} {unit}")
        return " ".join(parts) or "0 s"
    if isinstance(value, (int, float)):
        return f"{value} s"
    return str(value)


class Describer:
    """Describe triggers, conditions and actions in one language."""

    def __init__(self, language: str, entity_name: NameFn, device_name: NameFn) -> None:
        """Initialize with name lookups for entities and devices."""
        self.t = _T.get(language, _T["en"])
        self._entity_name = entity_name
        self._device_name = device_name
        self._weekdays = dict(p.split(":") for p in self.t["weekdays"].split(","))

    # Helpers -------------------------------------------------------------
    def _entities(self, value: Any) -> str:
        names = [self._entity_name(e) for e in _as_list(value) if isinstance(e, str)]
        if not names:
            return "?"
        if len(names) == 1:
            return names[0]
        return ", ".join(names[:-1]) + f" {self.t['or']} " + names[-1]

    def _join(self, parts: Iterable[str], word: str = "and") -> str:
        parts = [p for p in parts if p]
        if not parts:
            return self.t["nothing"]
        if len(parts) == 1:
            return parts[0]
        return ", ".join(parts[:-1]) + f" {self.t[word]} " + parts[-1]

    @staticmethod
    def _kind(item: dict[str, Any], *keys: str) -> str | None:
        for key in keys:
            if isinstance(item.get(key), str):
                return item[key]
        return None

    # Triggers ------------------------------------------------------------
    def trigger(self, trig: Any) -> str:
        """Describe one trigger."""
        if not isinstance(trig, dict):
            return str(trig)
        t = self.t
        kind = self._kind(trig, "trigger", "platform") or "?"
        ent = trig.get("entity_id")
        suffix = t["for"].format(d=_fmt_duration(trig["for"])) if trig.get("for") else ""
        if kind == "state":
            e = self._entities(ent)
            if trig.get("attribute"):
                return t["state_attr"].format(a=trig["attribute"], e=e) + suffix
            to, frm = trig.get("to"), trig.get("from")
            if to is not None and frm is not None:
                return t["state_to_from"].format(e=e, f=frm, t=to) + suffix
            if to is not None:
                return t["state_to"].format(e=e, t=to) + suffix
            if frm is not None:
                return t["state_from"].format(e=e, f=frm) + suffix
            return t["state_any"].format(e=e) + suffix
        if kind == "numeric_state":
            e = self._entities(ent)
            above, below = trig.get("above"), trig.get("below")
            if above is not None and below is not None:
                return (
                    t["above_below"].format(e=e, a=self._entity_or_value(above), b=self._entity_or_value(below))
                    + suffix
                )
            if above is not None:
                return t["above"].format(e=e, a=self._entity_or_value(above)) + suffix
            return t["below"].format(e=e, b=self._entity_or_value(below)) + suffix
        if kind == "time":
            return t["time"].format(t=", ".join(self._entity_or_value(v) for v in _as_list(trig.get("at"))))
        if kind == "time_pattern":
            pattern = " ".join(f"{k}={trig[k]}" for k in ("hours", "minutes", "seconds") if k in trig)
            return t["time_pattern"].format(p=pattern or "?")
        if kind == "sun":
            text = t["sun"].format(ev=t.get(trig.get("event", ""), trig.get("event", "?")))
            if trig.get("offset"):
                text += t["offset"].format(o=_fmt_duration(trig["offset"]))
            return text
        if kind == "homeassistant":
            return t["ha_start"] if trig.get("event") == "start" else t["ha_stop"]
        if kind == "event":
            return t["event"].format(ev=", ".join(map(str, _as_list(trig.get("event_type")))))
        if kind == "template":
            return t["template"] + suffix
        if kind == "device":
            return t["device"].format(t=trig.get("type", "?"), d=self._device_name(trig.get("device_id", "")))
        if kind == "zone":
            return t["zone"].format(
                e=self._entities(ent),
                ev=t["leave"] if trig.get("event") == "leave" else t["enter"],
                z=self._entity_name(trig.get("zone", "?")),
            )
        if kind == "mqtt":
            return t["mqtt"].format(t=trig.get("topic", "?"))
        if kind == "webhook":
            return t["webhook"]
        if kind == "calendar":
            return t["calendar"].format(
                ev=t["cal_end"] if trig.get("event") == "end" else t["cal_start"],
                e=self._entities(ent),
            )
        if kind == "tag":
            return t["tag"]
        if kind == "conversation":
            return t["conversation"].format(c=" / ".join(map(str, _as_list(trig.get("command")))))
        return t["generic_trigger"].format(p=kind)

    def _entity_or_value(self, value: Any) -> str:
        if isinstance(value, str) and "." in value and " " not in value and not value[0].isdigit():
            return self._entity_name(value)
        return str(value)

    # Conditions ----------------------------------------------------------
    def condition(self, cond: Any) -> str:
        """Describe one condition."""
        t = self.t
        if isinstance(cond, str):
            return t["cond_template"]
        if not isinstance(cond, dict):
            return str(cond)
        kind = self._kind(cond, "condition") or "?"
        if kind in ("and", "or"):
            return "(" + self._join((self.condition(c) for c in _as_list(cond.get("conditions"))), kind) + ")"
        if kind == "not":
            return t["cond_not"].format(c=self._join(self.condition(c) for c in _as_list(cond.get("conditions"))))
        if kind == "state":
            states = " / ".join(map(str, _as_list(cond.get("state"))))
            return t["cond_state"].format(e=self._entities(cond.get("entity_id")), s=states)
        if kind == "numeric_state":
            e = self._entities(cond.get("entity_id"))
            above, below = cond.get("above"), cond.get("below")
            if above is not None and below is not None:
                return t["cond_between"].format(e=e, a=self._entity_or_value(above), b=self._entity_or_value(below))
            if above is not None:
                return t["cond_above"].format(e=e, a=self._entity_or_value(above))
            return t["cond_below"].format(e=e, b=self._entity_or_value(below))
        if kind == "time":
            parts = []
            if cond.get("after"):
                parts.append(t["cond_after"].format(a=self._entity_or_value(cond["after"])))
            if cond.get("before"):
                parts.append(t["cond_before"].format(b=self._entity_or_value(cond["before"])))
            if cond.get("weekday"):
                days = [self._weekdays.get(d, d) for d in _as_list(cond["weekday"])]
                parts.append(t["cond_weekday"].format(d=", ".join(days)))
            return t["cond_time"].format(t=" ".join(parts))
        if kind == "sun":
            parts = [f"{k} {t.get(cond[k], cond[k])}" for k in ("after", "before") if k in cond]
            return t["cond_sun"].format(t=", ".join(parts))
        if kind == "template":
            return t["cond_template"]
        if kind == "zone":
            return t["cond_zone"].format(
                e=self._entities(cond.get("entity_id")), z=self._entity_name(cond.get("zone", "?"))
            )
        if kind == "device":
            return t["device"].format(t=cond.get("type", "?"), d=self._device_name(cond.get("device_id", "")))
        return t["generic_condition"].format(p=kind)

    # Actions -------------------------------------------------------------
    def action(self, act: Any) -> str:
        """Describe one action step."""
        t = self.t
        if not isinstance(act, dict):
            return str(act)
        service = self._kind(act, "action", "service")
        if service:
            if service.startswith("notify."):
                return t["act_notify"] + f" ({service})"
            target = act.get("target") or {}
            targets: list[str] = []
            if isinstance(target, dict):
                targets += [self._entity_name(e) for e in _as_list(target.get("entity_id")) if isinstance(e, str)]
                targets += [self._device_name(d) for d in _as_list(target.get("device_id")) if isinstance(d, str)]
                targets += [str(a) for a in _as_list(target.get("area_id"))]
            if isinstance(act.get("entity_id"), (str, list)):
                targets += [self._entity_name(e) for e in _as_list(act["entity_id"]) if isinstance(e, str)]
            text = t["act_service"].format(s=service)
            if targets:
                text += t["act_target"].format(t=", ".join(targets))
            return text
        if "delay" in act:
            return t["act_delay"].format(d=_fmt_duration(act["delay"]))
        if "wait_template" in act:
            return t["act_wait_template"]
        if "wait_for_trigger" in act:
            return t["act_wait_trigger"]
        if "scene" in act:
            return t["act_scene"].format(s=self._entity_name(act["scene"]))
        if "event" in act:
            return t["act_event"].format(e=act["event"])
        if "choose" in act:
            return t["act_choose"].format(n=len(_as_list(act["choose"])) + (1 if "default" in act else 0))
        if "if" in act:
            cond = self._join(self.condition(c) for c in _as_list(act["if"]))
            text = t["act_if"].format(c=cond, t=self.actions_inline(act.get("then")))
            if act.get("else"):
                text += t["act_else"].format(e=self.actions_inline(act["else"]))
            return text
        if "repeat" in act:
            rep = act["repeat"] if isinstance(act["repeat"], dict) else {}
            n = t["act_repeat_count"].format(c=rep["count"]) if "count" in rep else t["act_repeat_loop"]
            return t["act_repeat"].format(n=n) + ": " + self.actions_inline(rep.get("sequence"))
        if "parallel" in act:
            return t["act_parallel"].format(n=len(_as_list(act["parallel"])))
        if "sequence" in act:
            return t["act_sequence"].format(n=len(_as_list(act["sequence"])))
        if "stop" in act:
            return t["act_stop"].format(r=act["stop"])
        if "variables" in act:
            return t["act_variables"]
        if "condition" in act:
            return t["act_condition"].format(c=self.condition(act))
        if "device_id" in act:
            return t["act_device"].format(t=act.get("type", "?"), d=self._device_name(act["device_id"]))
        kind = next(iter(act), "?")
        return t["generic_action"].format(p=kind)

    def actions_inline(self, actions: Any, limit: int = 3) -> str:
        """Short description of a list of actions (used inside if/repeat)."""
        acts = _as_list(actions)
        if len(acts) > limit:
            return self.t["steps"].format(n=len(acts))
        return self._join(self.action(a) for a in acts)

    # Whole configs -------------------------------------------------------
    def triggers_of(self, config: dict[str, Any]) -> list[str]:
        """All trigger sentences of an automation config."""
        return [self.trigger(x) for x in _as_list(config.get("triggers", config.get("trigger")))]

    def conditions_of(self, config: dict[str, Any]) -> list[str]:
        """All condition sentences of an automation config."""
        return [self.condition(x) for x in _as_list(config.get("conditions", config.get("condition")))]

    def actions_of(self, config: dict[str, Any], key: str = "actions") -> list[str]:
        """All action sentences of an automation or script config."""
        legacy = "action" if key == "actions" else key
        return [self.action(x) for x in _as_list(config.get(key, config.get(legacy)))]

    def blueprint_of(self, config: dict[str, Any]) -> str | None:
        """Sentence about the blueprint, if any."""
        bp = config.get("use_blueprint")
        if isinstance(bp, dict) and bp.get("path"):
            return self.t["blueprint"].format(b=bp["path"])
        return None

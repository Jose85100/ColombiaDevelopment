"""Laboratorio reproducible de cooperación técnica, datos exclusivamente ficticios.

No consulta personas, números o canales reales, no recibe reportes ni se conecta
a servicios. Las reglas son pedagógicas, no controles antifraude productivos.
"""
from dataclasses import dataclass
from enum import Enum
import argparse
import json


class Result(str, Enum):
    STANDARD = "Orientación general"
    REVIEW = "Revisión humana del patrón"
    VERIFY = "Comprobación adicional por canal oficial"
    ASSIST = "Orientación hacia banco, operador o autoridad"


@dataclass(frozen=True)
class Scenario:
    relevant_pattern: bool
    official_corroboration: bool
    editorial_review: bool
    current: bool
    corrected: bool
    affected_person: bool


SCENARIOS = {
    "isolated": Scenario(True, False, False, True, False, False),
    "unverified": Scenario(True, True, False, True, False, False),
    "corroborated": Scenario(True, True, True, True, False, False),
    "expired": Scenario(True, True, True, False, False, False),
    "corrected": Scenario(True, True, True, True, True, False),
    "unrelated": Scenario(False, True, True, True, False, False),
    "assistance": Scenario(False, False, False, False, False, True),
}


def recommend(scenario: Scenario) -> Result:
    """Orienta una comprobación de autenticidad, jamás una decisión sobre personas."""
    if scenario.affected_person:
        return Result.ASSIST
    if not scenario.relevant_pattern or not scenario.current or scenario.corrected:
        return Result.STANDARD
    if not scenario.official_corroboration or not scenario.editorial_review:
        return Result.REVIEW
    return Result.VERIFY


def main() -> None:
    parser = argparse.ArgumentParser(description="Laboratorio de escenarios ficticios; no admite datos reales.")
    parser.add_argument("scenario", nargs="?", choices=["all", *SCENARIOS], default="all")
    args = parser.parse_args()
    selected = SCENARIOS if args.scenario == "all" else {args.scenario: SCENARIOS[args.scenario]}
    print(json.dumps({
        "nature": "synthetic_educational_only",
        "scope": "contact_authenticity_not_person_attribution",
        "scenarios": [{"scenario": k, "recommendation": recommend(v).value}
                      for k, v in selected.items()],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

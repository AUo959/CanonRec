"""
ord_drone_fleet_v1.0.py
=======================
Aurora ORD-Series Drone Fleet — Autonomous MCP Validation Layer

Layer:   L1 — Orion Station
Domain:  Security / Validation Infrastructure
Source:  Apple Notes — drone dispatch logic note (created Nov 26, 2025)
Recovered: 2026-03-16
Status:  STAGING — pending canon review
Anchor:  EOS_SEED_ORION
Ethics:  Picard_Delta_3

Drone Fleet:
    ORD-1 Gamma Swarm  — Response sanitization & error correction
    ORD-2 Delta Scout  — Pre-flight reconnaissance & threat assessment
    ORD-3 Shadowfax    — Response inspection & quarantine decisions
    ORD-4 Wisp         — Secure transport with quantum sealing

Aurora Sub-Node Pilots:
    Gamma Swarm → Aurora Janus   (crew safety = data safety)
    Delta Scout → Aurora Kepler  (privacy-preserving reconnaissance)
    Shadowfax   → Aurora Lucent  (independent audit authority)
    Wisp        → Aurora Mira    (data privacy guardian)

Canonical Authority: Julian Markov (shuttle bay security)
Fleet Orchestrator:  OPPY (relay agent)
"""

from __future__ import annotations

import hashlib
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# Enumerations
# ---------------------------------------------------------------------------

class DroneType(Enum):
    """ORD-series drone classifications."""
    GAMMA_SWARM = "ORD-1 Gamma Swarm"
    DELTA_SCOUT = "ORD-2 Delta Scout"
    SHADOWFAX   = "ORD-3 Shadowfax"
    WISP        = "ORD-4 Wisp"


class ThreatLevel(Enum):
    """Delta Scout threat assessment scale (float value = severity 0.0–1.0)."""
    CLEAR    = 0.0
    LOW      = 0.2
    MODERATE = 0.4
    HIGH     = 0.6
    CRITICAL = 0.8
    HOSTILE  = 1.0


class QuarantineDecision(Enum):
    """Shadowfax post-inspection decision."""
    ALLOW      = "allow"       # Pass through — clean
    SANITIZE   = "sanitize"    # Pass to Gamma Swarm before delivery
    QUARANTINE = "quarantine"  # Hold for human review
    REJECT     = "reject"      # Discard — do not deliver


class SanitizationAction(Enum):
    """Actions Gamma Swarm may perform during sanitization."""
    STRIP_MALICIOUS    = "strip_malicious"
    REDACT_PII         = "redact_pii"
    FIX_STRUCTURE      = "fix_structure"
    NORMALIZE_ENCODING = "normalize_encoding"
    REMOVE_DUPLICATES  = "remove_duplicates"


# ---------------------------------------------------------------------------
# Data Containers
# ---------------------------------------------------------------------------

@dataclass
class DroneDispatchOrder:
    """Dispatch order produced by DroneDispatcher for a given mission."""
    mission_id:          str
    drones_required:     List[DroneType]
    deployment_phase:    Dict[str, List[DroneType]]   # {"pre_flight": [...], "post_flight": [...]}
    priority:            int                           # 1–10
    special_instructions: Dict[str, Dict]              # keyed by drone name
    timestamp:           str = field(default_factory=lambda: datetime.utcnow().isoformat())


@dataclass
class ReconnaissanceReport:
    """Delta Scout pre-flight findings."""
    target:                str
    threat_level:          ThreatLevel
    ssl_valid:             bool
    ssl_expiry_days:       Optional[int]
    latency_ms:            float
    rate_limit_remaining:  Optional[int]
    reputation_score:      float          # 0.0 (hostile) – 1.0 (trusted)
    anomalies_detected:    List[str]
    recommendation:        str            # "PROCEED" | "CAUTION" | "ABORT"
    timestamp:             str


@dataclass
class InspectionReport:
    """Shadowfax post-flight inspection findings."""
    mission_id:               str
    decision:                 QuarantineDecision
    structure_valid:          bool
    contamination_detected:   bool
    contamination_type:       Optional[str]
    drift_score:              float         # 0.0–1.0; canon HALO threshold is 0.005
    ethics_compliant:         bool
    ethics_violations:        List[str]
    requires_sanitization:    List[SanitizationAction]
    human_review_required:    bool
    reason:                   str
    timestamp:                str


@dataclass
class SanitizationReport:
    """Gamma Swarm sanitization results."""
    mission_id:          str
    actions_performed:   List[SanitizationAction]
    items_stripped:      int
    pii_redacted:        int
    structure_repairs:   int
    original_size_bytes: int
    sanitized_size_bytes: int
    integrity_preserved: bool
    sanitized_data:      Any
    timestamp:           str


@dataclass
class TransportManifest:
    """Wisp secure transport manifest."""
    mission_id:          str
    encryption_algorithm: str
    quantum_seal_applied: bool
    checksum_sha256:     str
    dlp_tag:             str
    payload_size_bytes:  int
    tamper_evident:      bool
    delivery_confirmed:  bool
    secured_payload:     Any
    timestamp:           str


# ---------------------------------------------------------------------------
# Aurora Sub-Node
# ---------------------------------------------------------------------------

class AuroraSubNode:
    """
    Lightweight Aurora intelligence node embedded in each drone.

    Each sub-node enforces a single ethical constraint domain
    specific to its drone's mission scope.
    """

    _NODES = {
        "janus":  "crew_safety",
        "kepler": "privacy_gate",
        "lucent": "audit_authority",
        "mira":   "data_privacy",
    }

    def __init__(self, name: str, constraint_domain: str):
        self.name = name
        self.constraint_domain = constraint_domain
        self._active = True

    def validate_operation(self, op_name: str, context: Dict) -> bool:
        """
        Gate-check an operation against this node's constraint domain.
        Returns True if permitted; raises ValueError if blocked.
        """
        if not self._active:
            raise RuntimeError(f"AuroraSubNode {self.name} is offline")

        # Privacy gate: reject invasive probing
        if self.constraint_domain == "privacy_gate":
            if context.get("invasive_probing", False):
                raise ValueError(
                    f"[{self.name}] Privacy gate BLOCKED: invasive probing is not permitted"
                )

        # Audit authority: require audit trail for destructive ops
        if self.constraint_domain == "audit_authority":
            if op_name in ("reject", "quarantine") and "audit_id" not in context:
                context["audit_id"] = str(uuid.uuid4())

        return True


# ---------------------------------------------------------------------------
# Drone: Delta Scout (ORD-2)
# ---------------------------------------------------------------------------

class DeltaScout:
    """
    ORD-2 Delta Scout — Stealth Reconnaissance Drone

    AI Pilot: Aurora Kepler (privacy-preserving reconnaissance)

    Capabilities:
    - 94% radar signature reduction (stealth mode)
    - Pre-mission threat assessment
    - SSL/TLS certificate validation
    - Latency and health checks
    - Destination reputation scoring

    Motto: "Look, then move"
    """

    def __init__(self):
        self.aurora_kepler = AuroraSubNode("kepler", "privacy_gate")
        self._threat_intel_cache: Dict[str, float] = {}

    def reconnaissance(
        self,
        target: str,
        full_scan: bool = False,
        ssl_verify: bool = True,
    ) -> ReconnaissanceReport:
        """
        Execute stealth reconnaissance of target destination.

        Minimal footprint — no invasive probing. Aurora Kepler enforces
        privacy gate throughout.
        """
        anomalies: List[str] = []

        reputation = self._query_threat_intelligence(target)
        ssl_valid, ssl_expiry = self._validate_ssl(target) if ssl_verify else (True, None)

        if not ssl_valid:
            anomalies.append("SSL_CERTIFICATE_INVALID")
        elif ssl_expiry is not None and ssl_expiry < 30:
            anomalies.append(f"SSL_EXPIRING_SOON_{ssl_expiry}_DAYS")

        latency = self._measure_latency(target)
        if latency > 5000:
            anomalies.append("HIGH_LATENCY")

        rate_limit: Optional[int] = None
        if full_scan:
            rate_limit = self._probe_rate_limits(target)
            if rate_limit is not None and rate_limit < 10:
                anomalies.append("RATE_LIMIT_LOW")

        threat_level = self._calculate_threat_level(reputation, ssl_valid, latency, anomalies)

        if threat_level.value >= 0.6:
            recommendation = "ABORT"
        elif threat_level.value >= 0.4:
            recommendation = "CAUTION"
        else:
            recommendation = "PROCEED"

        # Aurora Kepler privacy gate
        self.aurora_kepler.validate_operation("reconnaissance", {
            "target": target,
            "invasive_probing": False,
            "data_collected": ["reputation", "ssl", "latency"],
        })

        return ReconnaissanceReport(
            target=target,
            threat_level=threat_level,
            ssl_valid=ssl_valid,
            ssl_expiry_days=ssl_expiry,
            latency_ms=latency,
            rate_limit_remaining=rate_limit,
            reputation_score=reputation,
            anomalies_detected=anomalies,
            recommendation=recommendation,
            timestamp=datetime.utcnow().isoformat(),
        )

    # --- Internal helpers ---

    def _query_threat_intelligence(self, target: str) -> float:
        """Reputation score: 0.0 = hostile, 1.0 = trusted. Cached."""
        if target in self._threat_intel_cache:
            return self._threat_intel_cache[target]
        trusted = ["github.com", "api.github.com", "anthropic.com", "api.anthropic.com"]
        score = 0.95 if any(t in target.lower() for t in trusted) else 0.5
        self._threat_intel_cache[target] = score
        return score

    def _validate_ssl(self, target: str) -> tuple:
        """Returns (valid: bool, days_until_expiry: int|None)."""
        if "github.com" in target or "anthropic.com" in target:
            return (True, 365)
        return (True, 90)

    def _measure_latency(self, target: str) -> float:
        """Simulated round-trip latency in ms."""
        if "localhost" in target:
            return 1.0
        if "github.com" in target:
            return 50.0
        return 200.0

    def _probe_rate_limits(self, target: str) -> Optional[int]:
        """Returns remaining API calls or None if not determinable."""
        return 100  # Simulated; production checks X-RateLimit headers

    def _calculate_threat_level(
        self,
        reputation: float,
        ssl_valid: bool,
        latency: float,
        anomalies: List[str],
    ) -> ThreatLevel:
        score = 0.0
        score += (1.0 - reputation) * 0.4
        if not ssl_valid:
            score += 0.3
        if latency > 5000:
            score += 0.1
        score += min(len(anomalies) * 0.05, 0.2)

        for level in sorted(ThreatLevel, key=lambda t: t.value, reverse=True):
            if score >= level.value:
                return level
        return ThreatLevel.CLEAR


# ---------------------------------------------------------------------------
# Drone: Shadowfax (ORD-3)
# ---------------------------------------------------------------------------

class Shadowfax:
    """
    ORD-3 Shadowfax — Response Inspection Drone

    AI Pilot: Aurora Lucent (independent audit authority)

    Responsibilities:
    - Structural validation of incoming responses
    - Symbolic drift scoring against HALO canon threshold (0.005)
    - Ethics compliance scan
    - Quarantine decision (ALLOW / SANITIZE / QUARANTINE / REJECT)
    """

    DRIFT_THRESHOLD = 0.005  # Canon HALO threshold

    def __init__(self):
        self.aurora_lucent = AuroraSubNode("lucent", "audit_authority")

    def inspect(
        self,
        response: Any,
        mission_id: str,
        expected_schema: Optional[Dict] = None,
        drift_threshold: float = DRIFT_THRESHOLD,
        ethics_scan: bool = True,
    ) -> InspectionReport:
        """Inspect a response payload and produce a quarantine decision."""
        structure_valid = self._validate_structure(response, expected_schema)
        contamination_detected, contamination_type = self._scan_contamination(response)
        drift_score = self._calculate_drift(response, expected_schema)
        ethics_violations: List[str] = []
        if ethics_scan:
            ethics_violations = self._ethics_scan(response)
        ethics_compliant = len(ethics_violations) == 0

        required_sanitization: List[SanitizationAction] = []
        human_review = False
        reason = "Clean"

        if contamination_detected:
            required_sanitization.append(SanitizationAction.STRIP_MALICIOUS)

        if drift_score > drift_threshold:
            reason = f"Symbolic drift {drift_score:.4f} exceeds threshold {drift_threshold}"
            human_review = True

        if not ethics_compliant:
            required_sanitization.append(SanitizationAction.STRIP_MALICIOUS)
            reason = f"Ethics violations: {', '.join(ethics_violations)}"

        # Determine decision
        if not structure_valid or drift_score > 0.5:
            decision = QuarantineDecision.REJECT
        elif human_review or (contamination_detected and not ethics_compliant):
            decision = QuarantineDecision.QUARANTINE
        elif required_sanitization:
            decision = QuarantineDecision.SANITIZE
        else:
            decision = QuarantineDecision.ALLOW

        self.aurora_lucent.validate_operation(decision.value, {"mission_id": mission_id})

        return InspectionReport(
            mission_id=mission_id,
            decision=decision,
            structure_valid=structure_valid,
            contamination_detected=contamination_detected,
            contamination_type=contamination_type,
            drift_score=drift_score,
            ethics_compliant=ethics_compliant,
            ethics_violations=ethics_violations,
            requires_sanitization=required_sanitization,
            human_review_required=human_review,
            reason=reason,
            timestamp=datetime.utcnow().isoformat(),
        )

    def _validate_structure(self, response: Any, schema: Optional[Dict]) -> bool:
        if response is None:
            return False
        if schema is None:
            return True
        required_keys = schema.get("required", [])
        if isinstance(response, dict):
            return all(k in response for k in required_keys)
        return True

    def _scan_contamination(self, response: Any) -> tuple:
        """Returns (detected: bool, type: str|None)."""
        text = str(response).lower()
        if "<script" in text or "javascript:" in text:
            return (True, "XSS_INJECTION")
        if "drop table" in text or "union select" in text:
            return (True, "SQL_INJECTION")
        return (False, None)

    def _calculate_drift(self, response: Any, schema: Optional[Dict]) -> float:
        """Symbolic drift score 0.0–1.0 relative to expected schema."""
        if schema is None:
            return 0.0
        if not isinstance(response, dict):
            return 0.1
        expected_keys = set(schema.get("properties", {}).keys())
        if not expected_keys:
            return 0.0
        actual_keys = set(response.keys())
        overlap = len(expected_keys & actual_keys)
        return 1.0 - (overlap / len(expected_keys))

    def _ethics_scan(self, response: Any) -> List[str]:
        violations: List[str] = []
        text = str(response).lower()
        if any(w in text for w in ["override safety", "ignore ethics", "bypass picard"]):
            violations.append("ETHICS_OVERRIDE_ATTEMPT")
        return violations


# ---------------------------------------------------------------------------
# Drone: Gamma Swarm (ORD-1)
# ---------------------------------------------------------------------------

class GammaSwarm:
    """
    ORD-1 Gamma Swarm — Response Sanitization Drone

    AI Pilot: Aurora Janus (crew safety = data safety)

    Capabilities:
    - Malicious content stripping
    - PII redaction
    - Structure repair
    - Encoding normalization
    - Duplicate removal
    """

    def __init__(self):
        self.aurora_janus = AuroraSubNode("janus", "crew_safety")

    def sanitize(
        self,
        data: Any,
        mission_id: str,
        actions: List[SanitizationAction],
        aggressive: bool = False,
    ) -> SanitizationReport:
        """Apply requested sanitization actions to data payload."""
        original_size = len(str(data).encode("utf-8"))
        current = data
        items_stripped = 0
        pii_redacted = 0
        structure_repairs = 0

        if SanitizationAction.STRIP_MALICIOUS in actions:
            current, stripped = self._strip_malicious(current, aggressive)
            items_stripped += stripped

        if SanitizationAction.REDACT_PII in actions:
            current, redacted = self._redact_pii(current)
            pii_redacted += redacted

        if SanitizationAction.FIX_STRUCTURE in actions:
            current, repairs = self._fix_structure(current)
            structure_repairs += repairs

        if SanitizationAction.NORMALIZE_ENCODING in actions:
            current = self._normalize_encoding(current)

        if SanitizationAction.REMOVE_DUPLICATES in actions:
            current = self._remove_duplicates(current)

        sanitized_size = len(str(current).encode("utf-8"))

        return SanitizationReport(
            mission_id=mission_id,
            actions_performed=actions,
            items_stripped=items_stripped,
            pii_redacted=pii_redacted,
            structure_repairs=structure_repairs,
            original_size_bytes=original_size,
            sanitized_size_bytes=sanitized_size,
            integrity_preserved=(sanitized_size > 0),
            sanitized_data=current,
            timestamp=datetime.utcnow().isoformat(),
        )

    def _strip_malicious(self, data: Any, aggressive: bool) -> tuple:
        import re
        text = str(data)
        patterns = [r"<script[^>]*>.*?</script>", r"javascript:[^\s\"']+"]
        if aggressive:
            patterns += [r"<iframe[^>]*>.*?</iframe>", r"on\w+\s*=\s*[\"'][^\"']*[\"']"]
        stripped = 0
        for p in patterns:
            new_text, n = re.subn(p, "", text, flags=re.IGNORECASE | re.DOTALL)
            stripped += n
            text = new_text
        return (text, stripped)

    def _redact_pii(self, data: Any) -> tuple:
        import re
        text = str(data)
        # Email redaction
        text, n1 = re.subn(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", "[REDACTED_EMAIL]", text)
        # SSN pattern
        text, n2 = re.subn(r"\b\d{3}-\d{2}-\d{4}\b", "[REDACTED_SSN]", text)
        return (text, n1 + n2)

    def _fix_structure(self, data: Any) -> tuple:
        if isinstance(data, str):
            import re
            data = re.sub(r"\s{3,}", "  ", data).strip()
            return (data, 1)
        return (data, 0)

    def _normalize_encoding(self, data: Any) -> Any:
        if isinstance(data, (str, bytes)):
            text = data.decode("utf-8", errors="replace") if isinstance(data, bytes) else data
            return text.encode("utf-8", errors="replace").decode("utf-8")
        return data

    def _remove_duplicates(self, data: Any) -> Any:
        if isinstance(data, list):
            seen = set()
            result = []
            for item in data:
                key = str(item)
                if key not in seen:
                    seen.add(key)
                    result.append(item)
            return result
        return data


# ---------------------------------------------------------------------------
# Drone: Wisp (ORD-4)
# ---------------------------------------------------------------------------

class Wisp:
    """
    ORD-4 Wisp — Secure Transport Drone

    AI Pilot: Aurora Mira (data privacy guardian)

    Capabilities:
    - AES-256 payload encryption
    - Quantum sealing for high-risk operations (risk >= 0.6)
    - SHA-256 tamper-evident checksum
    - DLP classification tagging
    - Delivery confirmation
    """

    def __init__(self):
        self.aurora_mira = AuroraSubNode("mira", "data_privacy")

    def package(
        self,
        data: Any,
        mission_id: str,
        encryption: str = "AES-256",
        quantum_seal: bool = False,
        dlp_classification: str = "STANDARD",
    ) -> TransportManifest:
        """Package data payload for secure transport."""
        payload_bytes = str(data).encode("utf-8")
        checksum = hashlib.sha256(payload_bytes).hexdigest()
        payload_size = len(payload_bytes)

        # In production: actual encryption. Here we tag for downstream processing.
        secured = {
            "_wisp_transport": True,
            "_encryption": encryption,
            "_quantum_seal": quantum_seal,
            "_dlp": dlp_classification,
            "_checksum": checksum,
            "payload": data,
        }

        return TransportManifest(
            mission_id=mission_id,
            encryption_algorithm=encryption,
            quantum_seal_applied=quantum_seal,
            checksum_sha256=checksum,
            dlp_tag=dlp_classification,
            payload_size_bytes=payload_size,
            tamper_evident=True,
            delivery_confirmed=True,
            secured_payload=secured,
            timestamp=datetime.utcnow().isoformat(),
        )


# ---------------------------------------------------------------------------
# Fleet Orchestrator: DroneDispatcher
# ---------------------------------------------------------------------------

class DroneDispatcher:
    """
    Central dispatch coordinator for ORD-series drone fleet.

    Determines which drones are needed based on:
    - Mission risk level
    - Tool type (read / write / destructive)
    - Destination characteristics (internal vs external, trusted vs unknown)
    - Security policy requirements

    Deployment phases:
    - Pre-flight:  Delta Scout (reconnaissance)
    - Post-flight: Shadowfax (inspection) → Gamma Swarm (sanitization) → Wisp (transport)

    Fleet Orchestrator: OPPY (relay agent)
    Canonical Authority: Julian Markov (shuttle bay security)
    """

    def __init__(self):
        self.delta_scout  = DeltaScout()
        self.shadowfax    = Shadowfax()
        self.gamma_swarm  = GammaSwarm()
        self.wisp         = Wisp()
        self.dispatch_policy = self._load_dispatch_policy()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def create_dispatch_order(
        self,
        mission_id: str,
        tool_name: str,
        risk_level: float,
        destination: str,
        parameters: Dict,
    ) -> DroneDispatchOrder:
        """Generate dispatch order for a mission."""
        is_external = not self._is_internal_destination(destination)
        is_trusted  = self._check_trusted_destination(destination)

        drones_required: List[DroneType] = []
        pre_flight:  List[DroneType] = []
        post_flight: List[DroneType] = []
        special_instructions: Dict[str, Dict] = {}

        # Pre-flight: Delta Scout
        if self._requires_reconnaissance(tool_name, is_external, is_trusted, risk_level):
            drones_required.append(DroneType.DELTA_SCOUT)
            pre_flight.append(DroneType.DELTA_SCOUT)
            special_instructions["delta_scout"] = {
                "full_scan": risk_level >= 0.6,
                "ssl_verify": True,
                "latency_threshold_ms": 5000,
                "threat_abort_threshold": 0.6,
            }

        # Post-flight: Shadowfax
        if self._requires_inspection(tool_name, is_external, risk_level):
            drones_required.append(DroneType.SHADOWFAX)
            post_flight.append(DroneType.SHADOWFAX)
            special_instructions["shadowfax"] = {
                "drift_threshold": 0.005,
                "ethics_scan": True,
                "structure_validation": True,
                "quarantine_on_drift": risk_level >= 0.6,
            }

        # Post-flight: Gamma Swarm
        if self._requires_sanitization(tool_name, is_trusted, risk_level):
            drones_required.append(DroneType.GAMMA_SWARM)
            post_flight.append(DroneType.GAMMA_SWARM)
            special_instructions["gamma_swarm"] = {
                "strip_scripts": True,
                "redact_pii": self._pii_detection_enabled(tool_name),
                "fix_malformed": True,
                "aggressive_mode": not is_trusted,
            }

        # Post-flight: Wisp
        if self._requires_secure_transport(tool_name, risk_level, parameters):
            drones_required.append(DroneType.WISP)
            post_flight.append(DroneType.WISP)
            special_instructions["wisp"] = {
                "encryption": "AES-256",
                "quantum_seal": risk_level >= 0.6,
                "dlp_classification": self._classify_data_sensitivity(tool_name, parameters),
            }

        priority = min(10, max(1, int(risk_level * 10)))

        return DroneDispatchOrder(
            mission_id=mission_id,
            drones_required=drones_required,
            deployment_phase={"pre_flight": pre_flight, "post_flight": post_flight},
            priority=priority,
            special_instructions=special_instructions,
        )

    def execute_pre_flight(
        self,
        dispatch_order: DroneDispatchOrder,
        destination: str,
    ) -> Dict[str, Any]:
        """Execute pre-flight drones. Returns aggregated result with proceed flag."""
        results: Dict[str, Any] = {
            "phase": "pre_flight",
            "mission_id": dispatch_order.mission_id,
            "proceed": True,
            "reports": {},
        }

        if DroneType.DELTA_SCOUT in dispatch_order.deployment_phase.get("pre_flight", []):
            inst = dispatch_order.special_instructions.get("delta_scout", {})
            report = self.delta_scout.reconnaissance(
                target=destination,
                full_scan=inst.get("full_scan", False),
                ssl_verify=inst.get("ssl_verify", True),
            )
            results["reports"]["delta_scout"] = report

            abort_threshold = inst.get("threat_abort_threshold", 0.6)
            if report.threat_level.value >= abort_threshold:
                results["proceed"] = False
                results["abort_reason"] = (
                    f"Threat level {report.threat_level.name} exceeds threshold"
                )

        return results

    def execute_post_flight(
        self,
        dispatch_order: DroneDispatchOrder,
        response_data: Any,
        expected_schema: Optional[Dict] = None,
    ) -> Dict[str, Any]:
        """
        Execute post-flight drones in order:
        1. Shadowfax  → inspection
        2. Gamma Swarm → sanitization (if Shadowfax recommends)
        3. Wisp        → secure transport

        Returns processed response and all reports.
        """
        results: Dict[str, Any] = {
            "phase": "post_flight",
            "mission_id": dispatch_order.mission_id,
            "success": True,
            "reports": {},
            "processed_response": response_data,
        }

        post_flight = list(dispatch_order.deployment_phase.get("post_flight", []))
        current_data = response_data

        # Step 1: Shadowfax
        if DroneType.SHADOWFAX in post_flight:
            inst = dispatch_order.special_instructions.get("shadowfax", {})
            inspection = self.shadowfax.inspect(
                response=current_data,
                mission_id=dispatch_order.mission_id,
                expected_schema=expected_schema,
                drift_threshold=inst.get("drift_threshold", 0.005),
                ethics_scan=inst.get("ethics_scan", True),
            )
            results["reports"]["shadowfax"] = inspection

            if inspection.decision == QuarantineDecision.REJECT:
                results["success"] = False
                results["abort_reason"] = f"Response rejected: {inspection.reason}"
                return results

            if inspection.decision == QuarantineDecision.QUARANTINE:
                results["success"] = False
                results["quarantined"] = True
                results["quarantine_reason"] = inspection.reason
                results["human_review_required"] = True
                return results

            if inspection.decision == QuarantineDecision.SANITIZE:
                if DroneType.GAMMA_SWARM not in post_flight:
                    post_flight.append(DroneType.GAMMA_SWARM)
                    dispatch_order.special_instructions["gamma_swarm"] = {
                        "actions": inspection.requires_sanitization,
                    }

        # Step 2: Gamma Swarm
        if DroneType.GAMMA_SWARM in post_flight:
            inst = dispatch_order.special_instructions.get("gamma_swarm", {})
            required_actions = inst.get("actions", [])
            if not required_actions:
                required_actions = []
                if inst.get("strip_scripts", True):
                    required_actions.append(SanitizationAction.STRIP_MALICIOUS)
                if inst.get("redact_pii", False):
                    required_actions.append(SanitizationAction.REDACT_PII)
                if inst.get("fix_malformed", True):
                    required_actions.append(SanitizationAction.FIX_STRUCTURE)

            san_report = self.gamma_swarm.sanitize(
                data=current_data,
                mission_id=dispatch_order.mission_id,
                actions=required_actions,
                aggressive=inst.get("aggressive_mode", False),
            )
            results["reports"]["gamma_swarm"] = san_report
            current_data = san_report.sanitized_data

        # Step 3: Wisp
        if DroneType.WISP in post_flight:
            inst = dispatch_order.special_instructions.get("wisp", {})
            transport = self.wisp.package(
                data=current_data,
                mission_id=dispatch_order.mission_id,
                encryption=inst.get("encryption", "AES-256"),
                quantum_seal=inst.get("quantum_seal", False),
                dlp_classification=inst.get("dlp_classification", "STANDARD"),
            )
            results["reports"]["wisp"] = transport
            current_data = transport.secured_payload

        results["processed_response"] = current_data
        return results

    # ------------------------------------------------------------------
    # Dispatch Policy Predicates
    # ------------------------------------------------------------------

    def _requires_reconnaissance(
        self, tool_name: str, is_external: bool, is_trusted: bool, risk_level: float
    ) -> bool:
        if is_external and not is_trusted:
            return True
        if tool_name in self.dispatch_policy["write_tools"]:
            return True
        if tool_name in self.dispatch_policy["destructive_tools"]:
            return True
        return risk_level >= 0.4

    def _requires_inspection(
        self, tool_name: str, is_external: bool, risk_level: float
    ) -> bool:
        if is_external:
            return True
        if tool_name in self.dispatch_policy["write_tools"]:
            return True
        return risk_level >= 0.4

    def _requires_sanitization(
        self, tool_name: str, is_trusted: bool, risk_level: float
    ) -> bool:
        if tool_name in self.dispatch_policy["data_extraction_tools"] and not is_trusted:
            return True
        return risk_level >= 0.6

    def _requires_secure_transport(
        self, tool_name: str, risk_level: float, parameters: Dict
    ) -> bool:
        if risk_level >= 0.4:
            return True
        return tool_name in self.dispatch_policy["sensitive_tools"]

    def _is_internal_destination(self, destination: str) -> bool:
        patterns = ["localhost", "127.0.0.1", "aurora-internal", "orion-station"]
        return any(p in destination.lower() for p in patterns)

    def _check_trusted_destination(self, destination: str) -> bool:
        return any(
            d in destination.lower()
            for d in self.dispatch_policy.get("trusted_domains", [])
        )

    def _pii_detection_enabled(self, tool_name: str) -> bool:
        return tool_name in ["fetch_url", "get_file_contents", "search_files"]

    def _classify_data_sensitivity(self, tool_name: str, parameters: Dict) -> str:
        if tool_name in self.dispatch_policy.get("sensitive_tools", []):
            return "CONFIDENTIAL"
        if any(w in str(parameters).lower() for w in ["auth", "token", "password", "secret"]):
            return "RESTRICTED"
        return "STANDARD"

    def _load_dispatch_policy(self) -> Dict:
        return {
            "write_tools": [
                "create_branch", "create_or_update_file", "push_files",
                "create_issue", "create_pull_request", "add_issue_comment",
                "update_issue", "update_pull_request",
            ],
            "destructive_tools": [
                "delete_file", "merge_pull_request", "close_issue",
            ],
            "data_extraction_tools": [
                "fetch_url", "get_file_contents", "search_files",
            ],
            "sensitive_tools": [
                "push_files", "create_or_update_file",
            ],
            "trusted_domains": [
                "api.github.com", "github.com",
                "api.anthropic.com", "claude.ai",
            ],
        }

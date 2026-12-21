"""Typed models for the CSOAI public API."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Region:
    """A regulatory region (e.g. EU, UK, US, CN)."""

    id: str = ""
    name: str = ""
    status: str = ""
    status_label: str = ""
    color: str = ""
    days_to_deadline: int = 0
    deadline_date: str | None = None
    frameworks: list[str] = field(default_factory=list)
    agents: int = 0
    compliance_score: int = 0
    open_violations: int = 0
    code: str = ""
    active: bool = True

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> Region:
        region_code = str(body.get("code") or body.get("id") or "")
        region_id = str(body.get("id") or body.get("code") or "")
        return cls(
            id=region_id,
            name=str(body.get("name", "")),
            status=str(body.get("status", "")),
            status_label=str(body.get("status_label", "")),
            color=str(body.get("color", "")),
            days_to_deadline=int(body.get("days_to_deadline", 0)),
            deadline_date=(str(body["deadline_date"]) if body.get("deadline_date") else None),
            frameworks=list(body.get("frameworks", [])),
            agents=int(body.get("agents", 0)),
            compliance_score=int(body.get("compliance_score", 0)),
            open_violations=int(body.get("open_violations", 0)),
            code=region_code,
            active=bool(body.get("active", True)),
        )


@dataclass(frozen=True)
class Framework:
    """A compliance framework within a region."""

    id: str = ""
    name: str = ""
    region: str = ""
    status: str = ""
    effective_date: str | None = None

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> Framework:
        return cls(
            id=str(body.get("id", "")),
            name=str(body.get("name", "")),
            region=str(body.get("region", "")),
            status=str(body.get("status", "")),
            effective_date=(str(body["effective_date"]) if body.get("effective_date") else None),
        )


@dataclass(frozen=True)
class CrosswalkRow:
    """One row of the crosswalk mapping frameworks across regions."""

    domain: str = ""
    eu_ai_act: str = ""
    nist_ai_rmf: str = ""
    iso_42001: str = ""
    tc260: str = ""
    risk: str = ""
    source_framework: str = ""
    target_framework: str = ""
    mapping_type: str = ""
    confidence: float = 0.0
    articles: list[str] = field(default_factory=list)
    notes: str = ""

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> CrosswalkRow:
        return cls(
            domain=str(body.get("domain", "")),
            eu_ai_act=str(body.get("eu_ai_act", "")),
            nist_ai_rmf=str(body.get("nist_ai_rmf", "")),
            iso_42001=str(body.get("iso_42001", "")),
            tc260=str(body.get("tc260", "")),
            risk=str(body.get("risk", "")),
            source_framework=str(body.get("source_framework", "")),
            target_framework=str(body.get("target_framework", "")),
            mapping_type=str(body.get("mapping_type", "")),
            confidence=float(body.get("confidence", 0.0)),
            articles=list(body.get("articles", [])),
            notes=str(body.get("notes", "")),
        )


@dataclass(frozen=True)
class DOMEStatus:
    """Status of the DOME (Data Observatory & Monitoring Engine)."""

    version: str = ""
    generated_at: str = ""
    status: str = ""
    layer: str = ""
    active_systems: int = 0
    pdca_cycles: int = 0
    mcp_servers: int = 0
    open_violations: int = 0
    avg_compliance: int = 0
    pending_approvals: int = 0
    last_updated: str = ""
    regions_online: int = 0
    frameworks_tracked: int = 0
    alerts_active: int = 0

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> DOMEStatus:
        stats = body.get("stats", {}) if isinstance(body.get("stats"), dict) else {}
        return cls(
            version=str(body.get("version", "")),
            generated_at=str(body.get("generated_at", "")),
            status=str(body.get("status", "")),
            layer=str(body.get("layer", "")),
            active_systems=int(stats.get("active_systems", body.get("active_systems", 0))),
            pdca_cycles=int(stats.get("pdca_cycles", body.get("pdca_cycles", 0))),
            mcp_servers=int(stats.get("mcp_servers", body.get("mcp_servers", 0))),
            open_violations=int(stats.get("open_violations", body.get("open_violations", 0))),
            avg_compliance=int(stats.get("avg_compliance", body.get("avg_compliance", 0))),
            pending_approvals=int(stats.get("pending_approvals", body.get("pending_approvals", 0))),
            last_updated=str(body.get("last_updated") or body.get("generated_at") or ""),
            regions_online=int(body.get("regions_online", 0)),
            frameworks_tracked=int(body.get("frameworks_tracked", 0)),
            alerts_active=int(body.get("alerts_active", 0)),
        )


@dataclass(frozen=True)
class CouncilVote:
    """A single council vote record."""

    topic: str = ""
    result: str = ""
    count: str = ""
    time: str = ""
    proposal_id: str = ""
    vote_id: str = ""
    region: str = ""
    outcome: str = ""
    date: str = ""
    ayes: int = 0
    nays: int = 0
    abstentions: int = 0

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> CouncilVote:
        vid = str(body.get("vote_id") or body.get("proposal_id") or "")
        pid = str(body.get("proposal_id") or body.get("vote_id") or "")
        outcome = str(body.get("outcome") or body.get("result") or "")
        result = str(body.get("result") or body.get("outcome") or "")
        return cls(
            topic=str(body.get("topic", "")),
            result=result,
            count=str(body.get("count", "")),
            time=str(body.get("time") or body.get("date") or ""),
            proposal_id=pid,
            vote_id=vid,
            region=str(body.get("region", "")),
            outcome=outcome,
            date=str(body.get("date") or body.get("time") or ""),
            ayes=int(body.get("ayes", 0)),
            nays=int(body.get("nays", 0)),
            abstentions=int(body.get("abstentions", 0)),
        )


@dataclass(frozen=True)
class SigilVerification:
    """Result of verifying a sigil / attestation identifier."""

    valid: bool = False
    cert_id: str = ""
    system_name: str = ""
    framework: str = ""
    compliance_score: float = 0.0
    issued_at: str | None = None
    expires_at: str | None = None
    issuer: str = ""
    status: str = ""
    sigil_id: str = ""
    entity: str = ""
    regulation: str = ""
    message: str = ""

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> SigilVerification:
        sid = str(body.get("sigil_id") or body.get("cert_id") or "")
        cid = str(body.get("cert_id") or body.get("sigil_id") or "")
        entity = str(body.get("entity") or body.get("system_name") or "")
        sys_name = str(body.get("system_name") or body.get("entity") or "")
        reg = str(body.get("regulation") or body.get("framework") or "")
        fw = str(body.get("framework") or body.get("regulation") or "")
        return cls(
            valid=bool(body.get("valid", False)),
            cert_id=cid,
            system_name=sys_name,
            framework=fw,
            compliance_score=float(body.get("compliance_score", 0.0)),
            issued_at=(str(body["issued_at"]) if body.get("issued_at") else None),
            expires_at=(str(body["expires_at"]) if body.get("expires_at") else None),
            issuer=str(body.get("issuer", "")),
            status=str(body.get("status", "")),
            sigil_id=sid,
            entity=entity,
            regulation=reg,
            message=str(body.get("message", "")),
        )


@dataclass(frozen=True)
class RegulatoryCountdown:
    """A countdown to a regulatory deadline."""

    name: str = ""
    days_remaining: int = 0
    deadline: str = ""
    color: str = ""
    framework_id: str = ""
    framework_name: str = ""
    region: str = ""
    urgency: str = ""

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> RegulatoryCountdown:
        fname = str(body.get("framework_name") or body.get("name") or "")
        name = str(body.get("name") or body.get("framework_name") or "")
        return cls(
            name=name,
            days_remaining=int(body.get("days_remaining", 0)),
            deadline=str(body.get("deadline", "")),
            color=str(body.get("color", "")),
            framework_id=str(body.get("framework_id", "")),
            framework_name=fname,
            region=str(body.get("region", "")),
            urgency=str(body.get("urgency", "")),
        )


@dataclass(frozen=True)
class ComplianceMap:
    """Top-level response from ``/api/map.json``."""

    version: str = ""
    generated_at: str = ""
    total_regions: int = 0
    total_frameworks: int = 0
    regions: list[Region] = field(default_factory=list)
    frameworks: list[Framework] = field(default_factory=list)
    global_stats: dict[str, int] = field(default_factory=dict)

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> ComplianceMap:
        regions = [Region.from_json(r) for r in body.get("regions", [])]
        frameworks = [Framework.from_json(f) for f in body.get("frameworks", [])]
        return cls(
            version=str(body.get("version", "")),
            generated_at=str(body.get("generated_at", "")),
            total_regions=int(body.get("total_regions", len(regions))),
            total_frameworks=int(body.get("total_frameworks", len(frameworks))),
            regions=regions,
            frameworks=frameworks,
            global_stats=body.get("global_stats", {}),
        )


@dataclass(frozen=True)
class Crosswalk:
    """Top-level response from ``/api/crosswalk.json``."""

    version: str = ""
    generated_at: str = ""
    total_frameworks: int = 0
    total_domains: int = 0
    frameworks: list[Framework] = field(default_factory=list)
    crosswalk: list[CrosswalkRow] = field(default_factory=list)

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> Crosswalk:
        return cls(
            version=str(body.get("version", "")),
            generated_at=str(body.get("generated_at", "")),
            total_frameworks=int(body.get("total_frameworks", 0)),
            total_domains=int(body.get("total_domains", 0)),
            frameworks=[Framework.from_json(f) for f in body.get("frameworks", [])],
            crosswalk=[CrosswalkRow.from_json(r) for r in body.get("crosswalk", [])],
        )


@dataclass(frozen=True)
class CouncilVotes:
    """Top-level response from ``/api/council/votes.json``."""

    version: str = ""
    generated_at: str = ""
    council: dict[str, Any] = field(default_factory=dict)
    nodes: list[dict[str, Any]] = field(default_factory=list)
    recent_votes: list[CouncilVote] = field(default_factory=list)
    vote_counts: dict[str, int] = field(default_factory=dict)

    @classmethod
    def from_json(cls, body: dict[str, Any]) -> CouncilVotes:
        return cls(
            version=str(body.get("version", "")),
            generated_at=str(body.get("generated_at", "")),
            council=body.get("council", {}),
            nodes=body.get("nodes", []),
            recent_votes=[CouncilVote.from_json(v) for v in body.get("recent_votes", [])],
            vote_counts=body.get("vote_counts", {}),
        )

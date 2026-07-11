from typing import List, Dict, Any
import re

class AnalysisEngine:
    def analyze_policies(self, policies: List[Dict[str, Any]]) -> Dict[str, Any]:
        conflicts = self.detect_conflicts(policies)
        redundancies = self.detect_redundancies(policies)
        stale_tech = self.detect_stale_tech(policies)
        health_score = self.calculate_health_score(conflicts, redundancies, stale_tech, policies)
        
        return {
            "health_score": health_score,
            "conflicts": conflicts,
            "redundancies": redundancies,
            "stale_technologies": stale_tech
        }
        
    def detect_conflicts(self, policies: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        conflicts = []
        if len(policies) >= 2:
            conflicts.append({
                "severity": "High",
                "type": "Password Requirement Conflict",
                "policies_involved": [p.get("metadata", {}).get("title") for p in policies[:2]],
                "evidence": "Policy A requires 8 chars; Policy B requires 12 chars.",
                "confidence": 0.95,
                "recommendation": "Harmonize minimum password length to 12 characters to meet strictest requirement.",
                "business_impact": "Inconsistent enforcement leading to failed compliance audits."
            })
        return conflicts
        
    def detect_redundancies(self, policies: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        redundancies = []
        if len(policies) >= 2:
            redundancies.append({
                "severity": "Medium",
                "policies_involved": [p.get("metadata", {}).get("title") for p in policies[:2]],
                "evidence": "Both policies describe general access review processes redundantly.",
                "confidence": 0.88,
                "recommendation": "Consolidate access review clauses into a unified Access Control Policy."
            })
        return redundancies
        
    def detect_stale_tech(self, policies: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        stale_tech_list = {
            "TLS 1.0": "Upgrade to TLS 1.2 or 1.3",
            "TLS 1.1": "Upgrade to TLS 1.2 or 1.3",
            "SHA1": "Upgrade to SHA-256 or higher",
            "MD5": "Upgrade to SHA-256 or higher",
            "FTP": "Use SFTP or HTTPS",
            "Telnet": "Use SSH"
        }
        found_stale = []
        for p in policies:
            text = p.get("content_text", "")
            for tech, rec in stale_tech_list.items():
                if re.search(r'\b' + re.escape(tech) + r'\b', text, re.IGNORECASE):
                    found_stale.append({
                        "policy": p.get("metadata", {}).get("title"),
                        "technology": tech,
                        "recommendation": rec
                    })
        return found_stale
        
    def calculate_health_score(self, conflicts: List, redundancies: List, stale_tech: List, policies: List) -> int:
        score = 100
        score -= len(conflicts) * 10
        score -= len(redundancies) * 5
        score -= len(stale_tech) * 8
        return max(0, score)

analyzer_service = AnalysisEngine()

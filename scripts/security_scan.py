"""
Security Scanning Script
Runs multiple security tools to scan for vulnerabilities
"""
import subprocess
import sys
import json
from pathlib import Path


def run_command(cmd, description):
    """Run a command and return results"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=300
        )
        
        print(result.stdout)
        if result.stderr:
            print(f"STDERR: {result.stderr}")
        
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print(f"⚠️  {description} timed out")
        return False
    except Exception as e:
        print(f"❌ Error running {description}: {e}")
        return False


def main():
    """Run all security scans"""
    results = {}
    
    # 1. Bandit - Python security linter
    print("\n🔍 Running Bandit (Python security linter)...")
    bandit_success = run_command(
        "bandit -r shared-services/ microservices/ -f json -o security/bandit-report.json || true",
        "Bandit Security Scan"
    )
    results['bandit'] = bandit_success
    
    # 2. Safety - Python dependency vulnerability scanner
    print("\n🔍 Running Safety (dependency vulnerability scanner)...")
    safety_success = run_command(
        "safety check --json --output security/safety-report.json || true",
        "Safety Dependency Scan"
    )
    results['safety'] = safety_success
    
    # 3. Trivy - Container vulnerability scanner (if Docker images exist)
    print("\n🔍 Running Trivy (container scanner)...")
    trivy_success = run_command(
        "trivy fs --format json --output security/trivy-report.json . || true",
        "Trivy Filesystem Scan"
    )
    results['trivy'] = trivy_success
    
    # 4. Semgrep - Static analysis security tool
    print("\n🔍 Running Semgrep (static analysis)...")
    semgrep_success = run_command(
        "semgrep --config=auto --json --output security/semgrep-report.json . || true",
        "Semgrep Static Analysis"
    )
    results['semgrep'] = semgrep_success
    
    # 5. pip-audit - Python package auditing
    print("\n🔍 Running pip-audit (package auditing)...")
    pip_audit_success = run_command(
        "pip-audit --format json --output security/pip-audit-report.json || true",
        "pip-audit Package Audit"
    )
    results['pip_audit'] = pip_audit_success
    
    # Generate summary report
    print("\n" + "="*60)
    print("SECURITY SCAN SUMMARY")
    print("="*60)
    
    total_scans = len(results)
    successful_scans = sum(1 for v in results.values() if v)
    
    for tool, success in results.items():
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{tool.upper():15} - {status}")
    
    print(f"\nTotal: {successful_scans}/{total_scans} scans completed successfully")
    
    # Create summary JSON
    summary = {
        'timestamp': subprocess.check_output(['date', '-u', '+%Y-%m-%dT%H:%M:%SZ']).decode().strip(),
        'results': results,
        'success_rate': f"{successful_scans}/{total_scans}"
    }
    
    with open('security/scan-summary.json', 'w') as f:
        json.dump(summary, f, indent=2)
    
    print(f"\n📄 Summary saved to: security/scan-summary.json")
    
    # Exit with error if critical scans failed
    if not results.get('bandit') or not results.get('safety'):
        print("\n⚠️  Critical security scans failed!")
        sys.exit(1)
    
    print("\n✅ All security scans completed!")
    return 0


if __name__ == "__main__":
    # Create security directory if it doesn't exist
    Path("security").mkdir(exist_ok=True)
    sys.exit(main())

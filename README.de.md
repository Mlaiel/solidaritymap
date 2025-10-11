# IA2GOOD - KI für das Gute 🌍🤖❤️

> **Version 1.0.0** | ✅ **Produktionsbereit** | [🇬🇧 English](README.en.md) | [🇫🇷 Français](README.fr.md) | [🇸🇦 العربية](README.ar.md)

*Humanitäre KI-Plattform, die Menschen in Not mit Helfern verbindet - angetrieben durch künstliche Intelligenz für maximale Wirkung.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-green.svg)](https://github.com/Mlaiel/ia2good/releases)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://github.com/Mlaiel/ia2good)
[![Status](https://img.shields.io/badge/status-produktion-success.svg)](PRODUCTION_STATUS.md)

---

## 🎯 Mission

**IA2GOOD** ist eine Open-Source-Plattform für humanitäre KI, die Mitgefühl in Aktion verwandelt. Wir nutzen künstliche Intelligenz, um:

- 🔍 **Identifizieren & Klassifizieren** humanitärer Fälle (Obdachlosenhilfe, Tierrettung, Notfallsituationen)
- 🤝 **Freiwillige Intelligent Zuordnen** basierend auf Fähigkeiten, Standort und Verfügbarkeit
- 📍 **Bedürfnisse Geolokalieren** in Echtzeit mit fortschrittlicher Kartierung und PostGIS
- 📊 **Wirkung Verfolgen** mit umfassenden Analysen und Berichten
- 🚨 **Sofort Benachrichtigen** nahegelegene Freiwillige, die sofort helfen können
- 🌐 **Global Operieren** mit mehrsprachiger Unterstützung (100+ Sprachen via IACherie-Integration)

Aufgebaut auf den Prinzipien von **Würde**, **Respekt** und **Inklusivität**, überbrückt IA2GOOD die Lücke zwischen Hilfesuchenden und Hilfsbereiten und fördert Gemeinschaften, in denen niemand - weder Mensch noch Tier - zurückgelassen wird.

---

## 🌟 Plattform-Module

### 1️⃣ IA2GOOD - Freiwilligenverwaltung
**Port: 8001** | [API-Dokumentation](http://localhost:8001/docs)

- 🤝 Erstellung und Verwaltung von Freiwilligenprofilen
- 📍 PostGIS-Geodatenabfragen (Freiwillige in der Nähe finden)
- 🎯 Intelligente Fall-Freiwilligen-Zuordnung
- 📊 Filterung nach Fähigkeiten & Sprachen
- ⭐ Zuverlässigkeitsbewertungssystem
- 📈 Echtzeit-Analyse-Dashboard

### 2️⃣ EduVerify - Bildungsüberprüfung
**Port: 8002** | [API-Dokumentation](http://localhost:8002/docs)

- 📚 Bildungsinhalte zu S3/MinIO hochladen
- ✅ **Echtes Faktenprüfen** (DuckDuckGo + Wikipedia APIs)
- 🧠 KI-gestützte Quiz-Generierung (OpenAI GPT-4o-mini)
- 📊 Analysen mit echten PostgreSQL-Daten
- 🌐 Mehrsprachige Unterstützung (100+ Sprachen)
- 💬 Echtzeit-Chatroom-System (WebSocket)

### 3️⃣ MedCare-AI - Medizinische Unterstützung
**Port: 8003** | [API-Dokumentation](http://localhost:8003/docs)

- 🏥 KI-Symptomprüfer
- 🩺 Diagnoseunterstützung
- 📋 Konsultationsverwaltung
- 📄 Medizinische Dokumenten-Upload & Analyse
- 💊 Rezeptverwaltung
- 🎥 WebRTC-Telemedizin (Videokonsultationen)

---

## 🚀 Schnellstart (5 Minuten)

### Voraussetzungen
- **Docker** 20.10+ & **Docker Compose** 2.0+
- **8GB RAM** minimum
- **20GB Festplatte** Speicherplatz

### Installation

```bash
# 1. Repository klonen
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good

# 2. Umgebungsdatei erstellen
cat > .env << 'EOF'
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good
REDIS_URL=redis://redis:6379/0
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
SECRET_KEY=ändern-sie-dies-in-produktion
EOF

# 3. Alle Dienste starten
docker-compose up -d

# 4. S3-Buckets erstellen
docker exec ia2good-minio mc alias set myminio http://localhost:9000 minioadmin minioadmin123
docker exec ia2good-minio mc mb myminio/eduverify-content
docker exec ia2good-minio mc mb myminio/ia2good-media

# 5. Gesundheitsprüfung
curl http://localhost:8001/health  # IA2GOOD
curl http://localhost:8002/health  # EduVerify
curl http://localhost:8003/health  # MedCare
```

### Zugriff auf Dienste

| Dienst | URL | Beschreibung |
|--------|-----|--------------|
| **IA2GOOD API** | http://localhost:8001/docs | Freiwilligenverwaltung |
| **EduVerify API** | http://localhost:8002/docs | Bildungsüberprüfung |
| **MedCare API** | http://localhost:8003/docs | Medizinische Unterstützung |
| **MinIO-Konsole** | http://localhost:9001 | S3-Speicher (minioadmin/minioadmin123) |
| **Frontend** | http://localhost:5173 | Web-Oberfläche |

---

## 🏗️ Architektur

### Infrastruktur (6 Dienste)

```
┌─────────────────────────────────────────────────────┐
│              IA2GOOD Plattform                      │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │  PostgreSQL  │  │    Redis     │  │  MinIO   │ │
│  │   + PostGIS  │  │   Cache      │  │  (S3)    │ │
│  │   Port 5432  │  │  Port 6379   │  │ Port 9000│ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │  IA2GOOD API │  │ EduVerify API│  │ MedCare  │ │
│  │   Port 8001  │  │  Port 8002   │  │Port 8003 │ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Technologie-Stack

**Backend:**
- FastAPI (Python 3.11+)
- SQLAlchemy ORM + GeoAlchemy2
- PostgreSQL 15 + PostGIS 3.3
- Redis 7 (Caching)
- MinIO (S3-kompatibler Speicher)

**Frontend:**
- React 18 + TypeScript
- Vite Build-System
- Tailwind CSS + shadcn/ui
- Mapbox GL JS

**KI/ML:**
- OpenAI GPT-4o-mini (Quiz-Generierung)
- DuckDuckGo API (Faktenprüfung)
- Wikipedia API (zuverlässige Quellen)
- spaCy (NLP-Verarbeitung)

**Infrastruktur:**
- Docker + Docker Compose
- Kubernetes-ready
- Prometheus + Grafana (Monitoring)

---

## 🧪 Tests & Validierung

### E2E-Testergebnisse ✅

| Testkategorie | Status | Details |
|---------------|--------|---------|
| **Infrastruktur** | ✅ 6/6 | Alle Dienste gesund |
| **API-Endpunkte** | ✅ 100+ | Swagger dokumentiert |
| **Datenbank** | ✅ 15+ Tabellen | PostgreSQL + PostGIS |
| **S3-Uploads** | ✅ 3/3 | MinIO funktioniert |
| **Faktenprüfung** | ✅ 4/4 | Echte Wikipedia-Quellen |
| **Analysen** | ✅ Echte Daten | PostgreSQL-Abfragen |

**Testbericht**: [E2E_TEST_RESULTS.md](docs/reports/E2E_TEST_RESULTS.md)

### Tests Ausführen

```bash
# Gesundheitsprüfungen
curl http://localhost:8001/health
curl http://localhost:8002/health
curl http://localhost:8003/health

# E2E-Testsuite ausführen
bash scripts/tests/test_e2e_production.sh

# Testdokumentation anzeigen
cat docs/reports/E2E_TEST_RESULTS.md
```

---

## 📚 Dokumentation

### Schnellzugriff

- 📖 [**Schnellstartanleitung**](QUICKSTART.md) - 5-Minuten-Setup
- 🚀 [**Produktionsstatus**](PRODUCTION_STATUS.md) - Systemstatus
- ✅ [**Validierungsbericht**](VALIDATION_FINALE.md) - Endgültige Validierung
- 🧪 [**E2E-Testergebnisse**](docs/reports/E2E_TEST_RESULTS.md) - Testbericht
- 🏗️ [**Architektur**](docs/architecture/) - Systemarchitektur
- 📘 [**API-Dokumentation**](http://localhost:8001/docs) - Swagger UI

### Modul-Dokumentation

- [IA2GOOD Backend](microservices/ia2good/README.md)
- [EduVerify Backend](microservices/eduverify/README.md)
- [MedCare Backend](microservices/medcare-ai/README.md)
- [MedCare Benutzerhandbuch](microservices/medcare-ai/USER_GUIDE.md)

---

## 🔧 Konfiguration

### Umgebungsvariablen

```bash
# Datenbank
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good

# Redis
REDIS_URL=redis://redis:6379/0

# S3/MinIO
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
S3_BUCKET_NAME=eduverify-content

# Sicherheit
SECRET_KEY=ihr-geheimer-schlüssel-ändern-in-produktion
JWT_ALGORITHM=HS256

# Externe APIs (Optional)
OPENAI_API_KEY=sk-...  # Für erweiterte Quiz-Generierung
```

### Docker-Befehle

```bash
# Alle Dienste starten
docker-compose up -d

# Alle Dienste stoppen
docker-compose down

# Logs anzeigen
docker-compose logs -f [dienst-name]

# Dienst neu starten
docker-compose restart [dienst-name]

# Zugriff auf Datenbank
docker exec -it ia2good-postgres psql -U ia2good -d ia2good
```

---

## 🎯 Hauptfunktionen

### ✅ Echte Implementierungen (Null Mocks)

| Funktion | Implementierung | Status |
|----------|-----------------|--------|
| **Faktenprüfung** | DuckDuckGo + Wikipedia APIs | ✅ Echt |
| **S3-Speicher** | MinIO mit boto3 | ✅ Echt |
| **Datenbank** | PostgreSQL 15 + PostGIS | ✅ Echt |
| **Cache** | Redis 7-alpine | ✅ Echt |
| **Analysen** | SQL-Abfragen mit Aggregationen | ✅ Echt |
| **Geolokalisierung** | PostGIS-Raumabfragen | ✅ Echt |
| **Quiz-Generierung** | OpenAI GPT-4o-mini | ✅ Echt |
| **WebRTC** | Signaling-Server (Telemedizin) | ✅ Echt |

### 🧠 KI-gestützte Funktionen

- **Intelligente Zuordnung**: Fähigkeiten + Standort + Verfügbarkeit
- **Fallklassifizierung**: NLP-gestützte Dringlichkeitserkennung
- **Faktenprüfung**: Echtzeit-Verifizierung mit 2+ Quellen
- **Quiz-Generierung**: KI-generierte Bildungsquizze
- **Symptomanalyse**: Medizinische KI-Unterstützung
- **Auto-Übersetzung**: Unterstützung für 100+ Sprachen (IACherie)

---

## 🤝 Beitragen

Wir begrüßen Beiträge! Siehe [CONTRIBUTING.md](CONTRIBUTING.md) für Richtlinien.

### Entwicklungsworkflow

1. Repository forken
2. Feature-Branch erstellen: `git checkout -b feature/erstaunliche-funktion`
3. Änderungen committen: `git commit -m 'Erstaunliche Funktion hinzufügen'`
4. Zum Branch pushen: `git push origin feature/erstaunliche-funktion`
5. Pull Request öffnen

---

## 📊 Produktionsstatus

**Version**: 1.0.0  
**Status**: ✅ **PRODUKTIONSBEREIT**  
**Letzte Aktualisierung**: 2025-10-11

### Metriken

| Metrik | Wert | Status |
|--------|------|--------|
| Aktive Dienste | 6/6 | ✅ 100% |
| Gesundheitsprüfungen | 6/6 BESTANDEN | ✅ 100% |
| API-Endpunkte | 100+ | ✅ Dokumentiert |
| Datenbanktabellen | 15+ | ✅ Betriebsbereit |
| S3-Uploads | 3/3 | ✅ Erfolg |
| Faktenprüfungen | 4/4 | ✅ Echte Quellen |
| Mocks | 0 | ✅ 100% echt |

**Vollständiger Bericht**: [PRODUCTION_STATUS.md](PRODUCTION_STATUS.md)

---

## 🛡️ Sicherheit

- 🔐 JWT-Authentifizierung
- 🔒 Passwort-Hashing (bcrypt)
- 🛡️ SQL-Injection-Prävention (ORM)
- 🔑 Umgebungsvariablen für Geheimnisse
- 🌐 CORS konfiguriert
- ✅ Eingabevalidierung (Pydantic)

Siehe [SECURITY.md](SECURITY.md) für Sicherheitslücken-Meldung.

---

## 📄 Lizenz

**MIT-Lizenz** - Siehe [LICENSE](LICENSE) für Details.

Open-Source und kostenlos für humanitäre Zwecke.

---

## 🙏 Danksagungen

Mit ❤️ von der Open-Source-Community erstellt.

Besonderer Dank an:
- Mitwirkende und Freiwillige weltweit
- KI/ML-Forscher, die humanitäre Technologie voranbringen
- Gemeinschaften, die uns vertrauen, ihren Nachbarn zu helfen
- Open-Source-Projekte, auf denen wir aufbauen

---

## 🌐 Mehrsprachige Unterstützung

Diese README ist verfügbar in:
- 🇬🇧 [**English**](README.en.md)
- 🇫🇷 [**Français**](README.fr.md)
- 🇩🇪 **Deutsch** (diese Datei)
- 🇸🇦 [**العربية**](README.ar.md)

---

## 📞 Support & Kontakt

- **Dokumentation**: [/docs](docs/)
- **Issues**: [GitHub Issues](https://github.com/Mlaiel/ia2good/issues)
- **Diskussionen**: [GitHub Discussions](https://github.com/Mlaiel/ia2good/discussions)

---

**Gemeinsam nutzen wir KI, um eine mitfühlendere Welt zu schaffen. 🌍🤖❤️**

*"Technologie im Dienste der Menschheit"*

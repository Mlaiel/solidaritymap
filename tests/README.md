# 📋 Test Suite README

## Vue d'ensemble

Ce répertoire contient les tests automatisés pour les modules Guardian et EduVerify du projet IA2GOOD.

## Structure des Tests

```
tests/
├── setup.ts                          # Configuration globale des tests
├── guardian/
│   └── accessibility.test.ts         # Tests accessibilité WCAG 2.1 AA/AAA
└── eduverify/
    └── e2e.test.ts                   # Tests end-to-end EduVerify
```

## Prérequis

### Installation des Dépendances de Test

```bash
npm install --save-dev \
  vitest \
  @testing-library/react \
  @testing-library/jest-dom \
  @testing-library/user-event \
  @axe-core/react \
  @vitest/ui \
  @vitest/coverage-v8 \
  jsdom \
  msw
```

## Configuration

### 1. Vérifier vitest.config.ts

Le fichier `vitest.config.ts` à la racine du projet configure:
- Environnement jsdom pour tests React
- Setup files
- Coverage reporters
- Path aliases

### 2. Setup Tests (tests/setup.ts)

Le fichier `tests/setup.ts` configure:
- Mocks globaux (localStorage, navigator.vibrate, etc.)
- Cleanup automatique après chaque test
- API mocks (Speech Recognition, Geolocation)

## Exécution des Tests

### Commandes Disponibles

Ajouter ces scripts dans `package.json`:

```json
{
  "scripts": {
    "test": "vitest",
    "test:ui": "vitest --ui",
    "test:coverage": "vitest --coverage",
    "test:watch": "vitest --watch",
    "test:guardian": "vitest tests/guardian",
    "test:eduverify": "vitest tests/eduverify"
  }
}
```

### Exécuter les Tests

```bash
# Tous les tests (mode watch)
npm test

# Tests Guardian seulement
npm run test:guardian

# Tests EduVerify seulement
npm run test:eduverify

# Interface UI interactive
npm run test:ui

# Avec coverage
npm run test:coverage
```

## Tests Guardian (Accessibilité)

### Catégories de Tests

1. **Contrast Ratios (WCAG AAA)**
   - Texte normal: ratio > 7:1
   - Texte large: ratio > 4.5:1
   - Composants UI: ratio > 3:1

2. **Screen Reader Compatibility**
   - Labels ARIA sur tous éléments interactifs
   - Navigation clavier complète
   - Focus visuel distinct
   - Landmarks ARIA

3. **Haptic Feedback**
   - Support Vibration API
   - Patterns distincts par urgence
   - Feedback sur interactions
   - Désactivation possible

4. **Visual Alerts**
   - Flash fullscreen (HIGH urgency)
   - Couleurs distinctes par niveau
   - Pas de dépendance couleur seule
   - Durée d'affichage appropriée

5. **Audio Independence**
   - App utilisable sans audio
   - Alternatives visuelles toujours présentes
   - Transcription temps réel

6. **High Visibility Mode**
   - Contraste maximum
   - Texte et icônes agrandis
   - Animations désactivées

7. **SOS Button Critical Tests**
   - Triple tap → SOS instantané
   - Long press → countdown
   - Haptic feedback
   - Pulsation visuelle

8. **Accessibility Settings**
   - Tous paramètres modifiables
   - Preview alertes
   - Persistance paramètres

9. **Performance & Battery**
   - Détection audio optimisée
   - GPS polling optimisé
   - Consommation < 10% par heure

10. **E2E Integration Tests**
    - Détection danger → Alerte
    - SOS d'urgence complet
    - Communication assistée

### Commandes Spécifiques

```bash
# Tests accessibilité seulement
npm test -- tests/guardian/accessibility

# Tests avec détails verbeux
npm test -- --reporter=verbose tests/guardian

# Tests avec UI interactive
npm run test:ui
```

## Tests EduVerify (E2E)

### Catégories de Tests

1. **Content Upload Multi-Format**
   - Texte direct
   - Fichiers PDF, DOCX
   - URLs (articles, vidéos YouTube)
   - Fichiers audio (MP3)
   - Validation formats/tailles

2. **Content Analysis AI**
   - Détection langue automatique
   - Extraction topics
   - Détection niveau académique
   - Calcul difficulté
   - Extraction concepts clés

3. **Quiz Generation**
   - Génération standard (10Q, medium)
   - Qualité questions
   - Explications réponses
   - Différents niveaux (easy, hard)
   - Support multilingue

4. **Quiz Interface**
   - Navigation questions
   - Sélection réponses
   - Progress bar
   - Timer (optionnel)
   - Soumission
   - Affichage résultats

5. **Fact-Checking**
   - Vérification faits simples
   - Détection faits faux
   - Faits partiellement vrais
   - Faits non vérifiables
   - Sources crédibles
   - Batch checking

6. **Explanations**
   - Génération explications
   - Versions simplifiées
   - Exemples concrets
   - Références académiques

7. **Analytics & Progress**
   - Statistiques utilisateur
   - Progression par sujet
   - Recommandations personnalisées
   - Leaderboard
   - Export données

8. **Multilingual Support**
   - Interface FR/EN/AR
   - Direction RTL (arabe)
   - Génération contenu multilingue
   - Détection dialectes

9. **Performance**
   - Upload < 5s (PDF 10 pages)
   - Génération quiz < 30s
   - Fact-checking < 10s/fait
   - Interface réactive < 100ms

10. **E2E Complete Workflows**
    - Upload → Quiz → Résultats
    - Fact-check live lecture
    - Apprentissage personnalisé

### Commandes Spécifiques

```bash
# Tests EduVerify seulement
npm test -- tests/eduverify

# Tests avec mock API
npm test -- --environment=jsdom tests/eduverify

# Tests avec coverage
npm run test:coverage -- tests/eduverify
```

## Mock Service Worker (MSW)

Pour tester les appels API, configurer MSW:

### 1. Créer tests/mocks/handlers.ts

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.post('/api/eduverify/content/upload', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: 'mock-content-123',
        status: 'processing',
        title: 'Test Content',
      })
    );
  }),

  rest.post('/api/eduverify/quizzes/generate', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: 'mock-quiz-123',
        questions: [
          {
            id: 'q1',
            question: 'Test question?',
            choices: ['A', 'B', 'C', 'D'],
            correct: 0,
          },
        ],
      })
    );
  }),

  rest.post('/api/guardian/sos/trigger', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: 'mock-sos-123',
        status: 'countdown',
        countdown_seconds: 10,
      })
    );
  }),
];
```

### 2. Créer tests/mocks/server.ts

```typescript
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

### 3. Configurer dans tests/setup.ts

```typescript
import { server } from './mocks/server';

// Start server avant tous tests
beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));

// Reset handlers après chaque test
afterEach(() => server.resetHandlers());

// Close server après tous tests
afterAll(() => server.close());
```

## Coverage Reports

Après `npm run test:coverage`, les rapports sont générés dans:

```
coverage/
├── index.html          # Rapport HTML interactif
├── coverage-final.json # Données JSON
└── lcov.info          # Format LCOV
```

Ouvrir `coverage/index.html` dans un navigateur pour voir:
- Pourcentage coverage par fichier
- Lignes couvertes/non couvertes
- Branches non testées

### Objectifs Coverage

- **Statements**: > 80%
- **Branches**: > 75%
- **Functions**: > 80%
- **Lines**: > 80%

## Bonnes Pratiques

### 1. Nommage des Tests

```typescript
// ✅ BON: Descriptif et spécifique
test('Triple tap sur bouton SOS déclenche alerte instantanée', () => {});

// ❌ MAUVAIS: Vague
test('Bouton fonctionne', () => {});
```

### 2. Arrange-Act-Assert Pattern

```typescript
test('Upload PDF extrait le texte correctement', async () => {
  // Arrange: Setup
  const file = new File(['content'], 'test.pdf', { type: 'application/pdf' });
  
  // Act: Action
  const result = await uploadContent(file);
  
  // Assert: Vérification
  expect(result.status).toBe('success');
  expect(result.extractedText).toBeDefined();
});
```

### 3. Cleanup et Isolation

```typescript
describe('Feature', () => {
  beforeEach(() => {
    // Setup avant chaque test
  });
  
  afterEach(() => {
    // Cleanup après chaque test
    vi.clearAllMocks();
  });
});
```

### 4. Tests Async/Await

```typescript
test('API call réussit', async () => {
  const result = await fetchData();
  expect(result).toBeDefined();
});
```

## Debugging Tests

### 1. Mode Debug

```bash
# Run tests en mode debug
node --inspect-brk node_modules/.bin/vitest --run

# Puis connecter Chrome DevTools à chrome://inspect
```

### 2. Console Logs

```typescript
import { screen, debug } from '@testing-library/react';

test('Debug component', () => {
  render(<Component />);
  
  // Print DOM tree
  screen.debug();
  
  // Print specific element
  const button = screen.getByRole('button');
  debug(button);
});
```

### 3. Only/Skip Tests

```typescript
// Exécuter seulement ce test
test.only('Test spécifique', () => {});

// Skip ce test
test.skip('Test à ignorer', () => {});
```

## CI/CD Integration

### GitHub Actions

Ajouter dans `.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      
      - name: Install dependencies
        run: npm ci
      
      - name: Run tests
        run: npm test -- --run
      
      - name: Generate coverage
        run: npm run test:coverage
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
```

## Ressources

### Documentation Officielle

- [Vitest](https://vitest.dev/)
- [Testing Library](https://testing-library.com/)
- [MSW](https://mswjs.io/)
- [WCAG 2.1](https://www.w3.org/WAI/WCAG21/quickref/)

### Guides

- [Testing React Components](https://kentcdodds.com/blog/common-mistakes-with-react-testing-library)
- [Accessibility Testing](https://web.dev/accessibility-testing/)

## Support

Pour questions ou problèmes:

1. Consulter documentation ci-dessus
2. Vérifier issues GitHub du projet
3. Créer nouvelle issue avec label `tests`

## Checklist Avant PR

- [ ] Tous tests passent (`npm test`)
- [ ] Coverage > 80% pour nouveaux fichiers
- [ ] Tests d'accessibilité passent
- [ ] Pas de `test.only` ou `test.skip` committés
- [ ] Mocks API configurés correctement
- [ ] Documentation tests mise à jour

---

**Dernière mise à jour**: Janvier 2025  
**Mainteneurs**: Équipe IA2GOOD

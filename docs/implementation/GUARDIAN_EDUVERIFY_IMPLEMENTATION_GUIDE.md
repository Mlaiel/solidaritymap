# 📘 GUARDIAN & EDUVERIFY - Frontend Implementation Guide

**Date**: January 2025  
**Status**: Complete ✅  
**Modules**: Guardian-Agent & EduVerify Interactive

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Guardian Module](#guardian-module)
3. [EduVerify Module](#eduverify-module)
4. [API Integration](#api-integration)
5. [Usage Examples](#usage-examples)
6. [Testing Guide](#testing-guide)
7. [Deployment](#deployment)

---

## 🎯 Overview

This guide provides comprehensive documentation for the Guardian and EduVerify frontend implementations, including all components, hooks, and integration patterns.

### Technology Stack

- **Framework**: React 18+ with TypeScript
- **UI Library**: shadcn/ui components
- **Styling**: Tailwind CSS
- **State Management**: React Hooks
- **API Communication**: Fetch API with custom hooks
- **Accessibility**: WCAG AA compliant

---

## 🛡️ Guardian Module

The Guardian module provides accessibility features for deaf and hard-of-hearing users.

### Components

#### 1. GuardianDashboard
Main dashboard component displaying SOS button, statistics, and recent alerts.

**Location**: `src/components/guardian/GuardianDashboard.tsx`

**Usage**:
```tsx
import { GuardianDashboard } from '@/components/guardian';

function App() {
  return <GuardianDashboard userId="user-123" />;
}
```

**Features**:
- Real-time hazard detection status
- SOS emergency button (prominent)
- Statistics dashboard
- Recent alerts timeline
- Quick actions menu

#### 2. SOSButton
Emergency SOS button with triple-tap and long-press functionality.

**Location**: `src/components/guardian/SOSButton.tsx`

**Usage**:
```tsx
import { SOSButton } from '@/components/guardian';

function EmergencyPanel() {
  const handleSOSTrigger = () => {
    console.log('SOS Triggered!');
    // API call to trigger SOS
  };

  return (
    <SOSButton 
      size="large"
      onTrigger={handleSOSTrigger}
      countdownSeconds={10}
    />
  );
}
```

**Features**:
- Triple-tap for instant SOS
- Long press (3s) for countdown SOS
- Haptic feedback patterns
- Visual countdown with cancel option
- ARIA labels for accessibility

#### 3. HazardAlert
Multi-level alert system for detected hazards.

**Location**: `src/components/guardian/HazardAlert.tsx`

**Usage**:
```tsx
import { HazardAlert } from '@/components/guardian';
import type { Hazard } from '@/components/guardian';

const hazard: Hazard = {
  id: '1',
  hazard_type: 'vehicle_horn',
  confidence: 0.95,
  urgency: 'HIGH',
  alert_message: '⚠️ VÉHICULE PROCHE',
  timestamp: new Date().toISOString(),
};

function App() {
  return <HazardAlert hazard={hazard} onDismiss={() => {}} />;
}
```

**Alert Levels**:
- **HIGH**: Fullscreen red flash with intense vibration
- **MEDIUM**: Top banner with moderate vibration
- **LOW**: Small notification with light vibration

#### 4. CommunicationInterface
Speech-to-Text and Text-to-Speech bidirectional communication.

**Location**: `src/components/guardian/CommunicationInterface.tsx`

**Usage**:
```tsx
import { CommunicationInterface } from '@/components/guardian';

function CommunicationPage() {
  return (
    <CommunicationInterface 
      mode="push-to-talk"
      onSpeechToText={(text) => console.log('Transcribed:', text)}
      onTextToSpeech={(text) => console.log('Speaking:', text)}
    />
  );
}
```

**Modes**:
- **continuous**: Always listening
- **push-to-talk**: Press to speak
- **text-only**: Text-to-speech only

**Features**:
- Real-time speech recognition
- Voice synthesis
- Conversation history
- Export conversations
- Quick phrase buttons

#### 5. AccessibilitySettings
Complete accessibility configuration interface.

**Location**: `src/components/guardian/AccessibilitySettings.tsx`

**Usage**:
```tsx
import { AccessibilitySettingsComponent } from '@/components/guardian';
import type { AccessibilitySettings } from '@/components/guardian';

function SettingsPage() {
  const [settings, setSettings] = useState<AccessibilitySettings>({
    hearing_level: 'deaf',
    haptic_feedback: true,
    visual_alerts: true,
    audio_alerts: false,
    auto_sos: true,
    sos_countdown: 10,
    vibration_intensity: 7,
    high_visibility_mode: false,
    emergency_contacts: [],
  });

  return (
    <AccessibilitySettingsComponent
      settings={settings}
      onSettingsChange={(updates) => setSettings({ ...settings, ...updates })}
      onSave={() => console.log('Saving settings...')}
    />
  );
}
```

**Configurable Options**:
- Hearing level (deaf, hard_of_hearing, cochlear_implant)
- Alert preferences (visual, haptic, audio)
- Vibration intensity (1-10 scale)
- SOS countdown duration (5-30 seconds)
- Emergency contacts (max 5)
- High visibility mode

### API Integration Hooks

**Location**: `src/hooks/guardian/useGuardianAPI.ts`

#### Available Hooks:

```tsx
import {
  useSOSTrigger,
  useSOSCancel,
  useHazardDetection,
  useSpeechToText,
  useTextToSpeech,
  useAccessibilitySettings,
} from '@/hooks/guardian/useGuardianAPI';

// SOS System
const { triggerSOS, isLoading, error } = useSOSTrigger();
await triggerSOS({
  location: { latitude: 48.8566, longitude: 2.3522 },
  trigger_type: 'manual',
});

// Hazard Detection
const { isListening, startDetection, stopDetection, submitFeedback } = useHazardDetection();
startDetection();
await submitFeedback('detection-id', 'correct', 'Good detection!');

// Speech Processing
const { transcribeAudio } = useSpeechToText();
const { synthesizeSpeech } = useTextToSpeech();

// Settings
const { saveSettings, loadSettings } = useAccessibilitySettings();
```

---

## 📚 EduVerify Module

The EduVerify module provides AI-powered educational tools including quiz generation and fact-checking.

### Components

#### 1. EduVerifyDashboard
Main dashboard with statistics, recent activity, and quick actions.

**Location**: `src/components/eduverify/EduVerifyDashboard.tsx`

**Usage**:
```tsx
import { EduVerifyDashboard } from '@/components/eduverify';

function App() {
  return <EduVerifyDashboard userId="user-123" />;
}
```

**Features**:
- User statistics (content, quizzes, scores)
- Recent content and quiz activity
- Learning recommendations
- Quick action buttons

#### 2. ContentUpload
Multi-format content upload with automatic processing.

**Location**: `src/components/eduverify/ContentUpload.tsx`

**Usage**:
```tsx
import { ContentUpload } from '@/components/eduverify';
import type { ContentUploadData } from '@/components/eduverify';

function UploadPage() {
  const handleUpload = async (data: ContentUploadData) => {
    console.log('Uploading:', data);
    // API call to upload content
  };

  return <ContentUpload onUpload={handleUpload} />;
}
```

**Supported Formats**:
- Text (direct input)
- PDF documents
- Video files (MP4, AVI, MOV)
- Audio files (MP3, WAV, M4A)
- URLs (articles, YouTube videos)

**Features**:
- Drag-and-drop file upload
- Subject and academic level selection
- 100+ language support
- Automatic processing status

#### 3. QuizInterface
Interactive quiz interface with timer and detailed review.

**Location**: `src/components/eduverify/QuizInterface.tsx`

**Usage**:
```tsx
import { QuizInterface } from '@/components/eduverify';
import type { Quiz } from '@/components/eduverify';

const quiz: Quiz = {
  id: '1',
  title: 'Photosynthèse',
  subject: 'Biologie',
  difficulty: 'medium',
  questions: [...],
  total_questions: 10,
  total_points: 100,
  passing_score: 60,
  time_limit_minutes: 15,
};

function QuizPage() {
  const handleSubmit = (answers: Record<string, number>) => {
    console.log('Submitted answers:', answers);
  };

  return <QuizInterface quiz={quiz} onSubmit={handleSubmit} />;
}
```

**Features**:
- Multiple choice questions
- Timer with countdown
- Progress indicator
- Question navigation
- Detailed review with explanations
- Score calculation and pass/fail

#### 4. FactCheckingInterface
Fact verification with AI-powered analysis.

**Location**: `src/components/eduverify/FactChecking.tsx`

**Usage**:
```tsx
import { FactCheckingInterface } from '@/components/eduverify';
import type { FactCheck } from '@/components/eduverify';

function FactCheckPage() {
  const handleCheck = async (claim: string): Promise<FactCheck> => {
    // API call to check fact
    return {
      id: '1',
      claim,
      verdict: 'true',
      confidence: 0.95,
      sources: [...],
      explanation: '...',
      ai_reasoning: '...',
      human_verified: false,
    };
  };

  return <FactCheckingInterface onCheck={handleCheck} />;
}
```

**Verdict Levels**:
- true
- mostly_true
- half_true
- mostly_false
- false
- unverified

**Features**:
- Single claim verification
- Batch fact-checking
- Source credibility display
- AI reasoning explanation
- External source links

### API Integration Hooks

**Location**: `src/hooks/eduverify/useEduVerifyAPI.ts`

#### Available Hooks:

```tsx
import {
  useContentUpload,
  useContentList,
  useQuizGeneration,
  useQuizSubmission,
  useQuizList,
  useFactCheck,
  useAnalytics,
  useExplanations,
} from '@/hooks/eduverify/useEduVerifyAPI';

// Content Management
const { uploadContent, isUploading } = useContentUpload();
const { fetchContent } = useContentList();

// Quiz System
const { generateQuiz, isGenerating } = useQuizGeneration();
await generateQuiz({
  content_id: 'content-123',
  num_questions: 10,
  difficulty: 'medium',
  language: 'fr',
});

const { submitQuiz } = useQuizSubmission();
await submitQuiz('quiz-123', { 'q1': 0, 'q2': 2 });

// Fact-Checking
const { checkFact, batchCheckFacts, isChecking } = useFactCheck();
const result = await checkFact('Napoléon est né en 1769');

// Analytics
const { fetchUserAnalytics, fetchProgress, fetchRecommendations } = useAnalytics();

// Explanations
const { generateExplanation, searchExplanations } = useExplanations();
```

---

## 🔗 API Integration

### Environment Configuration

Create a `.env` file in the project root:

```env
VITE_API_URL=http://localhost:8000
```

### Authentication

All API hooks expect an authentication token in localStorage:

```tsx
// Login example
const token = await loginUser(credentials);
localStorage.setItem('token', token);

// All hooks will automatically include:
// Authorization: Bearer ${token}
```

### Error Handling

All hooks provide error states:

```tsx
const { triggerSOS, isLoading, error } = useSOSTrigger();

if (error) {
  console.error('SOS trigger failed:', error);
}
```

---

## 🧪 Testing Guide

### Component Testing

```tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { SOSButton } from '@/components/guardian';

describe('SOSButton', () => {
  it('triggers SOS on triple tap', () => {
    const onTrigger = jest.fn();
    render(<SOSButton onTrigger={onTrigger} />);
    
    const button = screen.getByRole('button');
    fireEvent.click(button);
    fireEvent.click(button);
    fireEvent.click(button);
    
    expect(onTrigger).toHaveBeenCalled();
  });
});
```

### Accessibility Testing

Use tools like:
- **axe-core**: Automated accessibility testing
- **NVDA/JAWS**: Screen reader testing
- **Keyboard navigation**: Tab, Enter, Space, Arrow keys

```tsx
// Check ARIA labels
expect(screen.getByLabelText('SOS Emergency Button')).toBeInTheDocument();

// Check keyboard navigation
fireEvent.keyDown(button, { key: 'Enter' });
```

### Integration Testing

```tsx
import { renderHook, waitFor } from '@testing-library/react';
import { useSOSTrigger } from '@/hooks/guardian/useGuardianAPI';

describe('useSOSTrigger', () => {
  it('triggers SOS successfully', async () => {
    const { result } = renderHook(() => useSOSTrigger());
    
    await waitFor(() => {
      result.current.triggerSOS({
        location: { latitude: 0, longitude: 0 },
        trigger_type: 'manual',
      });
    });
    
    expect(result.current.error).toBeNull();
  });
});
```

---

## 🚀 Deployment

### Build for Production

```bash
npm run build
```

### Environment Variables

Production `.env`:

```env
VITE_API_URL=https://api.ia2good.com
```

### Performance Optimizations

- Code splitting with React.lazy()
- Image optimization
- Tree shaking (automatic with Vite)
- Minification (automatic)

### Accessibility Checklist

- ✅ All interactive elements have ARIA labels
- ✅ Keyboard navigation works
- ✅ Color contrast meets WCAG AA
- ✅ Focus indicators visible
- ✅ Screen reader compatible
- ✅ No animations for reduced motion preference

---

## 📞 Support

For issues or questions:
- Check the component documentation
- Review API integration examples
- Test with the provided mock data
- Consult the main README.md

---

**Document Version**: 1.0  
**Last Updated**: January 2025  
**Status**: Complete ✅

import React, { createContext, useContext, useState } from 'react';

export type LanguageCode = 'en' | 'hi' | 'ka' | 'ta' | 'te' | 'mr';

export interface LanguageOption {
  code: LanguageCode;
  name: string;
  nativeName: string;
}

export const SUPPORTED_LANGUAGES: LanguageOption[] = [
  { code: 'en', name: 'English', nativeName: 'English' },
  { code: 'hi', name: 'Hindi', nativeName: 'हिंदी' },
  { code: 'ka', name: 'Kannada', nativeName: 'ಕನ್ನಡ' },
  { code: 'ta', name: 'Tamil', nativeName: 'தமிழ்' },
  { code: 'te', name: 'Telugu', nativeName: 'తెలుగు' },
  { code: 'mr', name: 'Marathi', nativeName: 'मराठी' }
];

const TRANSLATIONS: Record<LanguageCode, Record<string, string>> = {
  en: {
    tagline: "India's Live EV Charging Network",
    subtagline: "Discover fast chargers, check live availability, and navigate range anxiety across Indian highways.",
    findChargerNearYou: "Find a Charger Near You",
    rangeCopilot: "Range Copilot (AI)",
    batterySimulator: "Indian Drain Simulator",
    liveStatusTicker: "Live Driver Updates",
    checkinModalTitle: "Report Live Station Status",
    leaderboard: "Leaderboard & Badges",
    community: "EV Community",
    voiceSearch: "Voice Assistant",
    arFinder: "AR Camera Compass",
    adminDashboard: "Admin Moderation",
    filterConnectors: "Connector Types",
    filterNetworks: "Operators",
    filterMinPower: "Min Power (kW)",
    free: "Free & Working",
    queue: "Queue Waiting",
    broken: "Broken / Out of Order",
    iced: "Blocked by Petrol Car (ICEd)",
    slow: "Slow Charging",
    fresh: "Live (Fresh)",
    recent: "Recent (30m)",
    decaying: "Decaying",
    stale: "Stale / Unknown",
    calculateRange: "Calculate Route & Range",
    checkinReward: "Report status to earn +50 XP"
  },
  hi: {
    tagline: "भारत का लाइव ईवी चार्जिंग नेटवर्क",
    subtagline: "फास्ट चार्जर्स खोजें, लाइव उपलब्धता देखें और भारतीय राजमार्गों पर रेंज की चिंता मुक्त यात्रा करें।",
    findChargerNearYou: "अपने पास चार्जर खोजें",
    rangeCopilot: "रेंज को-पायलट (एआई)",
    batterySimulator: "भारतीय सड़क बैटरी सिम्युलेटर",
    liveStatusTicker: "लाइव ड्राइवर अपडेट्स",
    checkinModalTitle: "लाइव स्टेशन स्थिति दर्ज करें",
    leaderboard: "लीडरबोर्ड और बैज",
    community: "ईवी समुदाय",
    voiceSearch: "वॉइस असिस्टेंट",
    arFinder: "एआर कैमरा कंपास",
    adminDashboard: "व्यवस्थापक मॉडरेशन",
    filterConnectors: "कनेक्टर प्रकार",
    filterNetworks: "नेटवर्क ऑपरेटर्स",
    filterMinPower: "न्यूनतम पावर (kW)",
    free: "खाली और चालू",
    queue: "कतार प्रतीक्षा",
    broken: "खराब / बंद",
    iced: "पेट्रोल कार द्वारा अवरुद्ध",
    slow: "धीमी चार्जिंग",
    fresh: "लाइव (ताज़ा)",
    recent: "हालिया (30 मिनट)",
    decaying: "संदेहास्पद",
    stale: "पुरानी जानकारी",
    calculateRange: "मार्ग और रेंज की गणना करें",
    checkinReward: "स्थिति रिपोर्ट करें और +50 XP पाएं"
  },
  ka: {
    tagline: "ಭಾರತದ ಲೈವ್ ಇವಿ ಚಾರ್ಜಿಂಗ್ ನೆಟ್‌ವರ್ಕ್",
    subtagline: "ವೇಗದ ಚಾರ್ಜರ್‌ಗಳನ್ನು ಹುಡುಕಿ, ಲೈವ್ ಲಭ್ಯತೆಯನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಸುರಕ್ಷಿತವಾಗಿ ಪ್ರಯಾಣಿಸಿ.",
    findChargerNearYou: "ನಿಮ್ಮ ಸಮೀಪವಿರುವ ಚಾರ್ಜರ್ ಹುಡುಕಿ",
    rangeCopilot: "ರೇಂಜ್ ಕೋ-ಪೈಲಟ್ (ಎಐ)",
    batterySimulator: "ರಸ್ತೆ ಬ್ಯಾಟರಿ ಸಿಮ್ಯುಲೇಟರ್",
    liveStatusTicker: "ಲೈವ್ ಚಾಲಕರ ಅಪ್‌ಡೇಟ್",
    checkinModalTitle: "ಲೈವ್ ಸ್ಥಿತಿ ವರದಿ ಮಾಡಿ",
    leaderboard: "ಲೀಡರ್‌ಬೋರ್ಡ್ ಮತ್ತು ಬ್ಯಾಡ್ಜ್‌ಗಳು",
    community: "ಇವಿ ಸಮುದಾಯ",
    voiceSearch: "ಧ್ವನಿ ಸಹಾಯಕ",
    arFinder: "ಎಆರ್ ಕ್ಯಾಮೆರಾ ದಿಕ್ಸೂಚಿ",
    adminDashboard: "ನಿರ್ವಾಹಕ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
    filterConnectors: "ಕನೆಕ್ಟರ್ ಪ್ರಕಾರಗಳು",
    filterNetworks: "ನೆಟ್‌ವರ್ಕ್‌ಗಳು",
    filterMinPower: "ಕನಿಷ್ಠ ಶಕ್ತಿ (kW)",
    free: "ಲಭ್ಯವಿದೆ ಮತ್ತು ಚಾಲನೆಯಲ್ಲಿದೆ",
    queue: "ಸರತಿ ಸಾಲಿನ ಕಾಯುವಿಕೆ",
    broken: "ಕೆಟ್ಟುಹೋಗಿದೆ",
    iced: "ಪೆಟ್ರೋಲ್ ಕಾರಿನಿಂದ ನಿರ್ಬಂಧಿಸಲಾಗಿದೆ",
    slow: "ನಿಧಾನ ಚಾರ್ಜಿಂಗ್",
    fresh: "ಲೈವ್ (ತಾಜಾ)",
    recent: "ಇತ್ತೀಚಿನದು",
    decaying: "ಹಳೆಯದಾಗುತ್ತಿದೆ",
    stale: "ಹಳೆಯ ಮಾಹಿತಿ",
    calculateRange: "ಮಾರ್ಗ ಮತ್ತು ರೇಂಜ್ ಲೆಕ್ಕಾಚಾರ",
    checkinReward: "ಸ್ಥಿತಿ ವರದಿ ಮಾಡಿ +50 XP ಪಡೆಯಿರಿ"
  },
  ta: {
    tagline: "இந்தியாவின் நேரடி EV சார்ஜிங் நெட்வொர்க்",
    subtagline: "வேகமான சார்ஜர்களைக் கண்டறிந்து நேரலை கிடைக்கும் தன்மையை சரிபார்க்கவும்.",
    findChargerNearYou: "அருகிலுள்ள சார்ஜரைக் கண்டறியவும்",
    rangeCopilot: "ரேஞ்ச் கோ-பைலட் (AI)",
    batterySimulator: "இந்திய சாலை பேட்டரி சிமுலேட்டர்",
    liveStatusTicker: "நேரலை ஓட்டுனர் புதுப்பிப்புகள்",
    checkinModalTitle: "நேரலை நிலையை தெரிவிக்கவும்",
    leaderboard: "முன்னிலை மற்றும் பேட்ஜ்கள்",
    community: "EV சமூகம்",
    voiceSearch: "குரல் உதவியாளர்",
    arFinder: "AR கேமரா திசைகாட்டி",
    adminDashboard: "நிர்வாகி பலகை",
    filterConnectors: "இணைப்பான் வகைகள்",
    filterNetworks: "நெட்வொர்க் ஆபரேட்டர்கள்",
    filterMinPower: "குறைந்தபட்ச பவர் (kW)",
    free: "இலவசமாக கிடைக்கிறது",
    queue: "வரிசை காத்திருப்பு",
    broken: "பழுதடைந்துள்ளது",
    iced: "பெட்ரோல் காரால் தடுக்கப்பட்டது",
    slow: "மெதுவான சார்ஜிங்",
    fresh: "நேரலை (புதியது)",
    recent: "சமீபத்திய",
    decaying: "பழையதாகிறது",
    stale: "பழைய தகவல்",
    calculateRange: "பாதையை கணக்கிடுங்கள்",
    checkinReward: "நிலையை பதிவு செய்து +50 XP பெறுங்கள்"
  },
  te: {
    tagline: "భారతదేశపు లైవ్ EV ఛార్జింగ్ నెట్‌వర్క్",
    subtagline: "ఫాస్ట్ ఛార్జర్‌లను కనుగొనండి, లైవ్ లభ్యతను తనిఖీ చేయండి.",
    findChargerNearYou: "మీ సమీపంలోని ఛార్జర్‌ను కనుగొనండి",
    rangeCopilot: "రేంజ్ కో-పైలట్ (AI)",
    batterySimulator: "ఇండియన్ రోడ్ బ్యాటరీ సిమ్యులేటర్",
    liveStatusTicker: "లైవ్ డ్రైవర్ అప్‌డేట్‌లు",
    checkinModalTitle: "లైవ్ స్టేటస్ నివేదించండి",
    leaderboard: "లీడర్‌బోర్డ్ & బ్యాడ్జ్‌లు",
    community: "EV కమ్యూనిటీ",
    voiceSearch: "వాయిస్ అసిస్టెంట్",
    arFinder: "AR కెమెరా కంపాస్",
    adminDashboard: "అడ్మిన్ డాష్‌బోర్డ్",
    filterConnectors: "కనెక్టర్ రకాలు",
    filterNetworks: "ఆపరేటర్లు",
    filterMinPower: "కనిష్ట పవర్ (kW)",
    free: "ఖాళీగా ఉంది",
    queue: "క్యూ వేచి ఉంది",
    broken: "పని చేయడం లేదు",
    iced: "పెట్రోల్ కార్ ఆక్రమించింది",
    slow: "నెమ్మదిగా ఛార్జింగ్",
    fresh: "తాజా లైవ్",
    recent: "ఇటీవలిది",
    decaying: "పాతబడుతోంది",
    stale: "పాత సమాచారం",
    calculateRange: "రూట్ మరియు రేంజ్ లెక్కించండి",
    checkinReward: "స్టేటస్ నివేదించి +50 XP పొందండి"
  },
  mr: {
    tagline: "भारताचे लाइव्ह ईव्ही चार्जिंग नेटवर्क",
    subtagline: "फास्ट चार्जर्स शोधा, लाइव्ह उपलब्धता तपासा आणि आत्मविश्वासाने प्रवास करा.",
    findChargerNearYou: "तुमच्या जवळील चार्जर शोधा",
    rangeCopilot: "रेंज को-पायलट (AI)",
    batterySimulator: "भारतीय रस्ते बॅटरी सिम्युलेटर",
    liveStatusTicker: "थेट चालक अपडेट्स",
    checkinModalTitle: "थेट स्थिती नोंदवा",
    leaderboard: "लीडरबोर्ड आणि बॅजेस",
    community: "ईव्ही समुदाय",
    voiceSearch: "व्हॉइस असिस्टंट",
    arFinder: "एआर कॅमेरा कंपास",
    adminDashboard: "प्रशासक नियंत्रण",
    filterConnectors: "कनेक्टर प्रकार",
    filterNetworks: "नेटवर्क ऑपरेटर्स",
    filterMinPower: "किमान पॉवर (kW)",
    free: "उपलब्ध आणि चालू",
    queue: "रांगेत प्रतीक्षा",
    broken: "बंद / नादुरुस्त",
    iced: "पेट्रोल कारने अडवलेले",
    slow: "हळू चार्जिंग",
    fresh: "थेट (ताजे)",
    recent: "अलीकडील",
    decaying: "संशयास्पद",
    stale: "जुनी माहिती",
    calculateRange: "मार्ग आणि रेंज मोजा",
    checkinReward: "स्थिती कळवा आणि +50 XP मिळवा"
  }
};

interface LanguageContextType {
  currentLanguage: LanguageCode;
  setLanguage: (lang: LanguageCode) => void;
  t: (key: string) => string;
}

const LanguageContext = createContext<LanguageContextType | undefined>(undefined);

export const LanguageProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [currentLanguage, setCurrentLanguage] = useState<LanguageCode>('en');

  const t = (key: string): string => {
    return TRANSLATIONS[currentLanguage]?.[key] || TRANSLATIONS.en[key] || key;
  };

  return (
    <LanguageContext.Provider value={{ currentLanguage, setLanguage: setCurrentLanguage, t }}>
      {children}
    </LanguageContext.Provider>
  );
};

export const useLanguage = () => {
  const context = useContext(LanguageContext);
  if (!context) throw new Error('useLanguage must be used within a LanguageProvider');
  return context;
};

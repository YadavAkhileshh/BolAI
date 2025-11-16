// lingo.config.js
module.exports = {
  projectId: "prj_rhbebcl2yxha14y2ojy61q78",
  locales: ["en", "hi", "ta", "bn"],
  sourceLocale: "en",
  directory: "prompts",
  
  glossary: {
    "startup": {
      hi: "स्टार्टअप",
      ta: "ஸ்டார்ட்அப்",
      bn: "স্টার্টআপ",
      notes: "Keep as transliteration, widely understood term"
    },
    "fintech": {
      hi: "फिनटेक",
      ta: "ஃபின்டெக்",
      bn: "ফিনটেক",
      notes: "Financial technology - use transliteration"
    },
    "elevator pitch": {
      hi: "elevator pitch",
      ta: "elevator pitch",
      bn: "elevator pitch",
      notes: "Business term - keep in English with local explanation"
    },
    "app store": {
      hi: "app store",
      ta: "app store", 
      bn: "app store",
      notes: "Technical term - universally understood"
    },
    "delivery": {
      hi: "डिलीवरी",
      ta: "டெலிவரி",
      bn: "ডেলিভারি",
      notes: "Common business term - use transliteration"
    },
    "digital marketing": {
      hi: "डिजिटल मार्केटिंग",
      ta: "டிஜிட்டல் மார்க்கெட்டிங்",
      bn: "ডিজিটাল মার্কেটিং",
      notes: "Professional term - transliterate"
    },
    "property": {
      hi: "प्रॉपर्टी",
      ta: "சொத்து",
      bn: "সম্পত্তি",
      notes: "Real estate context - use appropriate local term"
    },
    "BHK": {
      hi: "BHK",
      ta: "BHK",
      bn: "BHK",
      notes: "Bedroom-Hall-Kitchen - Indian real estate standard"
    },
    "connectivity": {
      hi: "कनेक्टिविटी",
      ta: "இணைப்பு",
      bn: "সংযোগ",
      notes: "Infrastructure term - localize appropriately"
    },
    "review": {
      hi: "रिव्यू",
      ta: "விமர்சனம்",
      bn: "রিভিউ",
      notes: "Feedback context - use familiar term"
    }
  },

  stringMeta: {
    "prompts.startup_pitch": {
      domain: "business",
      tone: "professional+local",
      region: "IN",
      context: "Fintech startup pitch for Indian small business market"
    },
    "prompts.property_desc": {
      domain: "real_estate",
      tone: "persuasive+local",
      region: "IN_urban",
      context: "Indian metropolitan property listing"
    },
    "prompts.app_review": {
      domain: "technology",
      tone: "balanced+authentic",
      region: "IN",
      context: "Food delivery app review with local food preferences"
    },
    "prompts.food_order": {
      domain: "hospitality",
      tone: "friendly+respectful",
      region: "IN",
      context: "Custom food order with local cuisine preferences"
    },
    "prompts.course_welcome": {
      domain: "education",
      tone: "welcoming+professional",
      region: "IN",
      context: "Digital marketing course for Indian market"
    }
  }
};
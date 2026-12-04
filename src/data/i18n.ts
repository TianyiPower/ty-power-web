import { SUPPORTED_LANGS, coreTranslations, type LangCode } from './i18nCore';
import { productTranslations } from './i18nProducts';

export { SUPPORTED_LANGS, type LangCode };

export const allTranslations: Record<LangCode, Record<string, string>> = {
  en: { ...coreTranslations.en, ...productTranslations.en },
  zh: { ...coreTranslations.zh, ...productTranslations.zh },
  ar: { ...coreTranslations.ar, ...productTranslations.ar },
  es: { ...coreTranslations.es, ...productTranslations.es },
  de: { ...coreTranslations.de, ...productTranslations.de },
  fr: { ...coreTranslations.fr, ...productTranslations.fr },
  it: { ...coreTranslations.it, ...productTranslations.it },
  ru: { ...coreTranslations.ru, ...productTranslations.ru },
};

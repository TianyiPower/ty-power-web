const ASSET_BASE = 'https://tianyipowerglobal.com';

export const companyInfo = {
  name: 'Hebei Tianyi Electric Appliance Co., Ltd.',
  shortName: 'Tianyi Power',
  tagline: 'Industrial Battery & Energy Storage Manufacturer',
  heroTitle: 'Engineered VRLA, Lead-Carbon & LiFePO4 Battery Manufacturing',
  heroSubtitle:
    'Established in Hebei, China with origins dating back to 1991. Delivering reliable standby power, deep-cycle gel, high-rate UPS, and lithium energy storage systems to over 80 regions worldwide.',
  logoDark: `${ASSET_BASE}/assets/tianyi-logo.png`,
  logoLight: `${ASSET_BASE}/assets/tianyi-logo-light.png`,
  brochureUrl: `${ASSET_BASE}/uploads/sfile/20241220/tianyi-battery-product-brochure.pdf`,
  contact: {
    person: 'Song Yang',
    role: 'International Sales Director',
    phone: '+86 166 3191 9138',
    phoneRaw: '+8616631919138',
    whatsappUrl: 'https://wa.me/8616631919138',
    email: 'yhc240110@gmail.com',
    productionAddress: 'Dongzhuang Industrial Zone, Julu County, Xingtai City, Hebei Province, China',
    marketingAddress: 'No. 119, Jianshe North Street, Julu County, Xingtai City, Hebei Province, China',
  },
  stats: [
    { value: '2001', unit: 'Est.', label: 'Battery plant founded (1991 origin)' },
    { value: '10+', unit: 'Lines', label: 'Automated VRLA & LFP production lines' },
    { value: '1.8M', unit: 'kVAh/yr', label: 'Combined lead-carbon & lithium capacity' },
    { value: '80+', unit: 'Regions', label: 'Global OEM/ODM export destinations' },
  ],
};

export interface FactoryPhoto {
  id: string;
  title: string;
  category: string;
  image: string;
  description: string;
}

export const factoryProfile = {
  headline: 'Modern Manufacturing Campus in Xingtai, Hebei',
  summary:
    'Spanning two dedicated manufacturing phases in Dongzhuang Industrial Zone, Hebei Tianyi integrates grid casting, automated plate pasting, precision assembly, computer-controlled formation, and 100% capacity testing under ISO 9001 quality control.',
  highlights: [
    {
      title: '1,500,000 kVAh Lead-Carbon Base',
      detail: 'Commissioned in 2025 with automated casting, curing chambers, and closed-loop environmental treatment.',
    },
    {
      title: '300,000 kVAh Lithium Division',
      detail: 'Expanded in 2024 with automated LFP cell sorting, laser welding, BMS integration, and aging test racks.',
    },
    {
      title: 'Full-Process Quality Traceability',
      detail: 'Every batch undergoes OCV, internal resistance, high-rate discharge, and airtightness inspection before shipment.',
    },
  ],
  photos: [
    {
      id: 'campus-aerial',
      title: 'Manufacturing Campus Aerial View',
      category: 'Campus Overview',
      image: `${ASSET_BASE}/uploads/images/20260804/4ad5a538739ff5f3cf32603b33bc3251.webp`,
      description: 'Bird’s-eye view of the Hebei Tianyi production base in Dongzhuang Industrial Zone, Julu County.',
    },
    {
      id: 'hq-building',
      title: 'Headquarters & Plant Exterior',
      category: 'Campus Overview',
      image: `${ASSET_BASE}/uploads/images/20241220/81fae6a70b1d7f72ea03a00643079365.webp`,
      description: 'Main administration building and standardized battery manufacturing workshops.',
    },
    {
      id: 'workshop-1',
      title: 'Automated Production Line I',
      category: 'Intelligent Workshop',
      image: `${ASSET_BASE}/uploads/images/20241010/98db451153b4fcea96201cf8e9c90dd9.jpg`,
      description: 'High-consistency plate processing and automated battery element assembly line.',
    },
    {
      id: 'workshop-2',
      title: 'Precision Grid & Plate Processing',
      category: 'Intelligent Workshop',
      image: `${ASSET_BASE}/uploads/images/20241010/c3045f4ab650ea86e5559f8257eee998.jpg`,
      description: 'High-tin alloy grid manufacturing ensuring low corrosion and extended float service life.',
    },
    {
      id: 'workshop-3',
      title: 'Automated Cast-On-Strap & Sealing',
      category: 'Assembly Line',
      image: `${ASSET_BASE}/uploads/images/20241010/a417b94a386b373ffa39c8a3e7e94e03.jpg`,
      description: 'Through-the-wall welding and heat-sealing stations for leak-free ABS containers.',
    },
    {
      id: 'workshop-4',
      title: 'Computer-Controlled Formation Workshop',
      category: 'Formation & Charging',
      image: `${ASSET_BASE}/uploads/images/20241010/a5a542752df69643d828714b25be465e.webp`,
      description: 'Digital formation cabinets ensuring uniform voltage and capacity across every battery block.',
    },
    {
      id: 'workshop-6',
      title: 'Automated Acid Filling & Vacuum System',
      category: 'Process Control',
      image: `${ASSET_BASE}/uploads/images/20241010/1adb96b0226e5ff96de93c1c11ec5009.webp`,
      description: 'Quantitative electrolyte dosing for AGM and nano-silica gel battery series.',
    },
    {
      id: 'workshop-7',
      title: 'Performance & Aging Test Center',
      category: 'Quality Inspection',
      image: `${ASSET_BASE}/uploads/images/20241010/709720d8a888e78f98b09f3aa7b2a0f8.jpg`,
      description: 'High-rate discharge and cycle-life laboratory validating IEC, GB/T, CE, and UL standards.',
    },
    {
      id: 'workshop-8',
      title: 'Finished Goods & Export Logistics',
      category: 'Warehousing',
      image: `${ASSET_BASE}/uploads/images/20241010/0c7b0aa6d059b15178ea2ebe69b68141.jpg`,
      description: 'Export-grade palletizing and final OCV inspection prior to container loading.',
    },
  ] as FactoryPhoto[],
  milestones: [
    { year: '1991', event: 'Originated as Julu County Electric Appliance Factory producing low-voltage electrical equipment.' },
    { year: '2001', event: 'Established Hebei Tianyi Electric Appliance Co., Ltd., launching dedicated VRLA battery manufacturing.' },
    { year: '2011–2014', event: 'Completed Phase I industrial plant and opened Shijiazhuang foreign trade center for global exports.' },
    { year: '2018', event: 'Achieved UL safety certification and provincial "Specialized & New" SME recognition.' },
    { year: '2020–2021', event: 'Launched lithium storage R&D and commissioned Phase II battery plant, doubling total output.' },
    { year: '2024', event: 'Expanded Lithium Battery Division to an annual production capacity of 300,000 kVAh.' },
    { year: '2025', event: 'Commissioned new Lead-Carbon battery manufacturing base reaching 1,500,000 kVAh annual output.' },
  ],
};

export interface ProductModel {
  model: string;
  voltageCapacity: string;
  dimensions: string;
  terminal: string;
  notes?: string;
}

export interface ProductSeries {
  slug: string;
  code: string;
  name: string;
  shortName: string;
  group: 'vrla-gel' | 'lead-carbon' | 'high-rate-telecom' | 'lithium';
  groupLabel: string;
  voltageRange: string;
  capacityRange: string;
  modelCount: number;
  image: string;
  secondaryImage?: string;
  summary: string;
  highlights: string[];
  applications: string[];
  models: ProductModel[];
}

export const productSeriesList: ProductSeries[] = [
  {
    slug: 'ty-series',
    code: 'TY',
    name: 'TY Series General Purpose AGM',
    shortName: 'General AGM VRLA',
    group: 'vrla-gel',
    groupLabel: 'VRLA & Gel',
    voltageRange: '4V / 6V / 12V',
    capacityRange: '1.3Ah – 18Ah',
    modelCount: 17,
    image: `${ASSET_BASE}/uploads/images/20241216/80e5cd94cebb61488746121486b364da.jpg`,
    summary:
      'Compact valve-regulated AGM batteries engineered for reliable standby float service, low self-discharge, and maintenance-free operation.',
    highlights: [
      'Sealed AGM technology with ≥99% gas recombination efficiency',
      'Spill-proof ABS container allowing multi-position installation',
      'Low internal resistance for stable standby & emergency discharge',
    ],
    applications: ['UPS Backup', 'Security & Alarm', 'Emergency Lighting', 'DC Power Panels', 'Traffic Signals', 'Medical Instruments'],
    models: [
      { model: 'TY 4V4Ah', voltageCapacity: '4V 4Ah', dimensions: '47 × 47 × 105 mm', terminal: 'F1 / F2' },
      { model: 'TY 4V6Ah', voltageCapacity: '4V 6Ah', dimensions: '70 × 47 × 105 mm', terminal: 'F1 / F2' },
      { model: 'TY 6V4Ah', voltageCapacity: '6V 4Ah', dimensions: '70 × 47 × 105 mm', terminal: 'F1 / F2' },
      { model: 'TY 6V4.5Ah', voltageCapacity: '6V 4.5Ah', dimensions: '70 × 47 × 105 mm', terminal: 'F1 / F2' },
      { model: 'TY 6V7Ah', voltageCapacity: '6V 7Ah', dimensions: '151 × 35 × 101 mm', terminal: 'F1 / F2' },
      { model: 'TY 6V12Ah', voltageCapacity: '6V 12Ah', dimensions: '151 × 51 × 100 mm', terminal: 'F1 / F2' },
      { model: 'TY 12V1.3Ah', voltageCapacity: '12V 1.3Ah', dimensions: '97 × 43 × 57 mm', terminal: 'F1' },
      { model: 'TY 12V4.5Ah', voltageCapacity: '12V 4.5Ah', dimensions: '90 × 70 × 105 mm', terminal: 'F1 / F2' },
      { model: 'TY 12V7Ah', voltageCapacity: '12V 7Ah', dimensions: '151 × 65 × 101 mm', terminal: 'F1 / F2' },
      { model: 'TY 12V10Ah', voltageCapacity: '12V 10Ah', dimensions: '151 × 99 × 100 mm', terminal: 'F2' },
      { model: 'TY 12V12Ah', voltageCapacity: '12V 12Ah', dimensions: '151 × 99 × 100 mm', terminal: 'F1 / F2' },
      { model: 'TY 12V18Ah', voltageCapacity: '12V 18Ah', dimensions: '181 × 77 × 167 mm', terminal: 'M5' },
    ],
  },
  {
    slug: 'tg-series',
    code: 'TG',
    name: 'TG Series Deep-Cycle Nano-Silica Gel',
    shortName: 'Deep-Cycle Gel',
    group: 'vrla-gel',
    groupLabel: 'VRLA & Gel',
    voltageRange: '12V',
    capacityRange: '24Ah – 250Ah',
    modelCount: 12,
    image: `${ASSET_BASE}/uploads/images/20241216/ce2182b2fb7743eb89f24b97ead28e9d.webp`,
    secondaryImage: `${ASSET_BASE}/uploads/images/20241216/a8e49f69941dc8f7f81b0e3505bfe53a.jpg`,
    summary:
      'Fumed nano-silica gel electrolyte immobilizes acid and prevents stratification, delivering superior deep-discharge recovery and wide temperature tolerance.',
    highlights: [
      'Nano-silica gel electrolyte eliminates acid stratification',
      'Wide operating temperature stability for outdoor cabinets & solar sites',
      'Heavy-duty grid design for deep-cycle renewable storage',
    ],
    applications: ['Solar & Wind Storage', 'Telecom Outdoor Sites', 'Rail & Subway', 'Hybrid Power Systems', 'Industrial UPS'],
    models: [
      { model: 'TG 12V24Ah', voltageCapacity: '12V 24Ah', dimensions: '165 × 125 × 174 mm', terminal: 'M6' },
      { model: 'TG 12V33Ah', voltageCapacity: '12V 33Ah', dimensions: '195 × 130 × 166 mm', terminal: 'M6' },
      { model: 'TG 12V40Ah', voltageCapacity: '12V 40Ah', dimensions: '196 × 166 × 175 mm', terminal: 'M6' },
      { model: 'TG 12V55Ah', voltageCapacity: '12V 55Ah', dimensions: '229 × 138 × 214 mm', terminal: 'M6' },
      { model: 'TG 12V65Ah', voltageCapacity: '12V 65Ah', dimensions: '350 × 167 × 174 mm', terminal: 'M8' },
      { model: 'TG 12V75Ah', voltageCapacity: '12V 75Ah', dimensions: '260 × 168 × 218 mm', terminal: 'M6 / M8' },
      { model: 'TG 12V100Ah', voltageCapacity: '12V 100Ah', dimensions: '330 × 173 × 222 mm', terminal: 'M8' },
      { model: 'TG 12V120Ah', voltageCapacity: '12V 120Ah', dimensions: '406 × 174 × 237 mm', terminal: 'M8' },
      { model: 'TG 12V150Ah', voltageCapacity: '12V 150Ah', dimensions: '484 × 170 × 240 mm', terminal: 'M8' },
      { model: 'TG 12V200Ah', voltageCapacity: '12V 200Ah', dimensions: '521 × 238 × 223 mm', terminal: 'M8' },
      { model: 'TG 12V250Ah', voltageCapacity: '12V 250Ah', dimensions: '520 × 267 × 225 mm', terminal: 'M8' },
    ],
  },
  {
    slug: 'pb-c-series',
    code: 'Pb-C',
    name: 'Pb-C Series Lead-Carbon Storage',
    shortName: 'Lead-Carbon ESS',
    group: 'lead-carbon',
    groupLabel: 'Lead-Carbon',
    voltageRange: '12V',
    capacityRange: '100Ah – 250Ah',
    modelCount: 5,
    image: `${ASSET_BASE}/uploads/images/20241216/63b1bdce832ae19851c65cc5cfef13ad.jpg`,
    secondaryImage: `${ASSET_BASE}/uploads/images/20241216/3719702d73c8356685ccbcf5db26b8fd.jpg`,
    summary:
      'Combines capacitive carbon materials in the negative electrode with high-tin thickened positive plates to inhibit sulfation under partial state of charge (PSoC).',
    highlights: [
      'Functional carbon additives prevent negative plate sulfation in PSoC cycling',
      'Fast charge acceptance & significantly extended cycle life vs standard VRLA',
      'Backed by our new 1.5M kVAh dedicated lead-carbon production base',
    ],
    applications: ['Peak Load Shifting', 'Industrial Microgrids', 'Renewable Energy Storage', 'Hybrid Diesel-Battery Telecom'],
    models: [
      { model: 'Pb-C 12V100Ah', voltageCapacity: '12V 100Ah', dimensions: '330 × 173 × 222 mm', terminal: 'M8' },
      { model: 'Pb-C 12V120Ah', voltageCapacity: '12V 120Ah', dimensions: '406 × 174 × 237 mm', terminal: 'M8' },
      { model: 'Pb-C 12V150Ah', voltageCapacity: '12V 150Ah', dimensions: '484 × 170 × 240 mm', terminal: 'M8' },
      { model: 'Pb-C 12V200Ah', voltageCapacity: '12V 200Ah', dimensions: '521 × 238 × 223 mm', terminal: 'M8' },
      { model: 'Pb-C 12V250Ah', voltageCapacity: '12V 250Ah', dimensions: '520 × 267 × 225 mm', terminal: 'M8' },
    ],
  },
  {
    slug: 'hr-series',
    code: 'HR',
    name: 'HR Series High-Rate UPS Battery',
    shortName: 'High-Rate UPS',
    group: 'high-rate-telecom',
    groupLabel: 'High-Rate & Rack',
    voltageRange: '12V (21W–510W/Cell)',
    capacityRange: '8.5Ah – 260Ah',
    modelCount: 15,
    image: `${ASSET_BASE}/uploads/images/20241216/f5e941637a33625dec96a858bc0ebf8e.jpg`,
    secondaryImage: `${ASSET_BASE}/uploads/images/20241216/a2ee962c17ffebc14966929dca3fe5db.jpg`,
    summary:
      'Purpose-built for 5–15 minute critical high-power backup, delivering 15%–25% higher power density than conventional AGM batteries.',
    highlights: [
      '15%–25% higher 15-minute constant-power output vs standard AGM',
      '3D/CCDR stamped grids & low-impedance through-partition welding',
      'Flame-retardant ABS casing option with UL & CE compliance',
    ],
    applications: ['IDC Data Centers', 'High-Power Modular UPS', 'Banking & Financial Servers', 'Semiconductor Fab Backup'],
    models: [
      { model: 'HR 1228W', voltageCapacity: '12V 8.5Ah (28W/cell)', dimensions: '151 × 65 × 100 mm', terminal: 'F1 / F2' },
      { model: 'HR 1233W', voltageCapacity: '12V 9Ah (33W/cell)', dimensions: '151 × 65 × 100 mm', terminal: 'F2' },
      { model: 'HR 1235W', voltageCapacity: '12V 9.3Ah (35W/cell)', dimensions: '151 × 65 × 100 mm', terminal: 'F2' },
      { model: 'HR 1237W', voltageCapacity: '12V 9.5Ah (37W/cell)', dimensions: '151 × 65 × 100 mm', terminal: 'F2' },
      { model: 'HR 1255W', voltageCapacity: '12V 14Ah (55W/cell)', dimensions: '151 × 98 × 101 mm', terminal: 'F2 / M5' },
      { model: 'HR 12112W', voltageCapacity: '12V 30Ah (112W/cell)', dimensions: '166 × 175 × 125 mm', terminal: 'M6' },
      { model: 'HR 12165W', voltageCapacity: '12V 42Ah (165W/cell)', dimensions: '197 × 165 × 170 mm', terminal: 'M6' },
      { model: 'HR 12200W', voltageCapacity: '12V 58Ah (200W/cell)', dimensions: '229 × 138 × 213 mm', terminal: 'M6' },
      { model: 'HR 12260W', voltageCapacity: '12V 73Ah (260W/cell)', dimensions: '260 × 168 × 215 mm', terminal: 'M8' },
      { model: 'HR 12460W', voltageCapacity: '12V 128Ah (460W/cell)', dimensions: '407 × 174 × 236 mm', terminal: 'M8' },
      { model: 'HR 12700W', voltageCapacity: '12V 200Ah (700W/cell)', dimensions: '522 × 240 × 224 mm', terminal: 'M8' },
      { model: 'HR 12730W', voltageCapacity: '12V 210Ah (730W/cell)', dimensions: '522 × 240 × 224 mm', terminal: 'M8' },
      { model: 'HR 12760W', voltageCapacity: '12V 210Ah (760W/cell)', dimensions: '522 × 240 × 224 mm', terminal: 'M8' },
      { model: 'HR 12800W', voltageCapacity: '12V 220Ah (800W/cell)', dimensions: '522 × 240 × 224 mm', terminal: 'M8' },
      { model: 'HR 12870W', voltageCapacity: '12V 260Ah (870W/cell)', dimensions: '521 × 269 × 225 mm', terminal: 'M8' },
    ],
  },
  {
    slug: 'ft-series',
    code: 'FT',
    name: 'FT Series Front-Terminal Telecom',
    shortName: 'Front-Terminal Rack',
    group: 'high-rate-telecom',
    groupLabel: 'High-Rate & Rack',
    voltageRange: '12V',
    capacityRange: '100Ah – 250Ah',
    modelCount: 5,
    image: `${ASSET_BASE}/uploads/images/20241216/497bd54baa6afaf27b4951a8dced78b5.webp`,
    secondaryImage: `${ASSET_BASE}/uploads/images/20241216/1ab360a45f3532802cea843a36b7903e.webp`,
    summary:
      'Slim footprint with front-access M8 copper terminals engineered for rapid installation and maintenance inside standard 19", 21", and 23" telecom racks.',
    highlights: [
      'Direct fit for standard 19" / 21" / 23" telecom & server cabinets',
      'Front-mounted M8 copper-core terminals simplify wiring & OCV checks',
      'Compliant with GB/T 19639.1-2014 & international telecom standards',
    ],
    applications: ['5G / 4G Base Stations', 'Indoor & Outdoor Cabinets', 'Rail Transit Signaling', 'Network Access Nodes'],
    models: [
      { model: 'FT 12V100Ah', voltageCapacity: '12V 100Ah', dimensions: '507 × 110 × 233 mm', terminal: 'Front M8' },
      { model: 'FT 12V150Ah', voltageCapacity: '12V 150Ah', dimensions: '567 × 110 × 296 mm', terminal: 'Front M8' },
      { model: 'FT 12V180Ah', voltageCapacity: '12V 180Ah', dimensions: '547 × 124 × 320 mm', terminal: 'Front M8' },
      { model: 'FT 12V200Ah', voltageCapacity: '12V 200Ah', dimensions: '547 × 124 × 320 mm', terminal: 'Front M8' },
      { model: 'FT 12V250Ah', voltageCapacity: '12V 250Ah', dimensions: '560 × 125 × 320 mm', terminal: 'Front M8' },
    ],
  },
  {
    slug: 'cn-series',
    code: 'CN',
    name: 'CN Series Long-Life Storage & Standby',
    shortName: 'Long-Life Storage',
    group: 'vrla-gel',
    groupLabel: 'VRLA & Gel',
    voltageRange: '12V',
    capacityRange: '100Ah – 250Ah',
    modelCount: 5,
    image: `${ASSET_BASE}/uploads/images/20241216/7c5c02262d0e7825eafb5fab404df4e6.jpg`,
    secondaryImage: `${ASSET_BASE}/uploads/images/20241216/5bf4997677343e38667b7964fa417da4.jpg`,
    summary:
      'Thick-plate durability designed for unconditioned high-temperature telecom stations, off-grid solar-wind systems, and municipal backup lighting.',
    highlights: [
      'Corrosion-resistant thick grids for prolonged float & cyclic durability',
      'Reliable operation in non-air-conditioned remote base stations',
      'Low water loss and maintenance-free sealed construction',
    ],
    applications: ['Off-Grid Wind & Solar', 'Solar Street Lighting', 'Remote Telecom Stations', 'Utility Substations'],
    models: [
      { model: 'CN 12V100Ah', voltageCapacity: '12V 100Ah', dimensions: '330 × 173 × 222 mm', terminal: 'M8' },
      { model: 'CN 12V120Ah', voltageCapacity: '12V 120Ah', dimensions: '406 × 174 × 237 mm', terminal: 'M8' },
      { model: 'CN 12V150Ah', voltageCapacity: '12V 150Ah', dimensions: '484 × 170 × 240 mm', terminal: 'M8' },
      { model: 'CN 12V200Ah', voltageCapacity: '12V 200Ah', dimensions: '521 × 238 × 223 mm', terminal: 'M8' },
      { model: 'CN 12V250Ah', voltageCapacity: '12V 250Ah', dimensions: '520 × 267 × 225 mm', terminal: 'M8' },
    ],
  },
  {
    slug: 'li-ion-series',
    code: 'LFP',
    name: 'Li-ion Series LFP Energy Storage',
    shortName: 'LiFePO4 ESS Systems',
    group: 'lithium',
    groupLabel: 'LiFePO4 ESS',
    voltageRange: '25.6V – 768V',
    capacityRange: '2.56kWh – 115.2kWh',
    modelCount: 7,
    image: `${ASSET_BASE}/uploads/images/20260615/6c2f22d6d43369ac0145fb85852f3358.webp`,
    secondaryImage: `${ASSET_BASE}/uploads/images/20260615/80626044366022c44c09d3edb90027de.webp`,
    summary:
      'Modular lithium iron phosphate (LiFePO4) systems spanning residential low-voltage wall/floor packs to high-voltage rack stacks with smart CAN/RS485 BMS.',
    highlights: [
      '≥4,000 cycles at 80% DOD (25°C, 0.5C) with Tier-1 prismatic LFP cells',
      'Integrated BMS supporting RS485, CAN, and WiFi inverter protocols',
      'Scalable from 2.56kWh home backup up to 115.2kWh 768V C&I clusters',
    ],
    applications: ['Residential Solar ESS', 'C&I Peak Shaving', 'High-Voltage UPS & Microgrid', 'Backup Power Replacement'],
    models: [
      { model: 'TY-LE25', voltageCapacity: '25.6V 100Ah (2.56 kWh)', dimensions: 'Residential LV Pack · IP30', terminal: 'RS485 / CAN' },
      { model: 'TY-LE52', voltageCapacity: '51.2V 100Ah (5.12 kWh)', dimensions: 'Residential LV Pack · IP30', terminal: 'RS485 / CAN' },
      { model: 'TY-LE80', voltageCapacity: '51.2V 150Ah (7.68 kWh)', dimensions: 'Residential LV Pack · IP30', terminal: 'RS485 / CAN' },
      { model: 'TY-LS51', voltageCapacity: '51.2V 100Ah (5.12 kWh)', dimensions: 'Stacked / Floor ESS', terminal: 'RS485 / CAN' },
      { model: 'TY-LS105', voltageCapacity: '51.2V 205Ah (10.49 kWh)', dimensions: 'Stacked / Floor ESS', terminal: 'RS485 / CAN' },
      { model: 'TY-LS160', voltageCapacity: '51.2V 314Ah (16.07 kWh)', dimensions: 'High-Capacity LV ESS', terminal: 'RS485 / CAN' },
      { model: 'TY-HES150', voltageCapacity: '204.8V–768V 150Ah (30.7–115.2 kWh)', dimensions: '675 × 444 × 1195 mm (System)', terminal: 'HV Stack · CAN/WiFi/RS485' },
    ],
  },
];

export interface CertificateItem {
  id: string;
  title: string;
  category: 'international' | 'honor';
  badge: string;
  image: string;
}

export const certificatesList: CertificateItem[] = [
  {
    id: 'iso9001',
    title: 'ISO 9001 Quality Management System',
    category: 'international',
    badge: 'ISO 9001',
    image: `${ASSET_BASE}/uploads/images/20241011/0a475aa91ebb1a2098185858ea265b9a.jpg`,
  },
  {
    id: 'ce-cert',
    title: 'CE European Conformity Certificate',
    category: 'international',
    badge: 'CE Marked',
    image: `${ASSET_BASE}/uploads/images/20241011/a157ac309d3481c36efa663b85be2fd6.webp`,
  },
  {
    id: 'sgs-cert',
    title: 'SGS Verification & Testing Certificate',
    category: 'international',
    badge: 'SGS Verified',
    image: `${ASSET_BASE}/uploads/images/20241011/fbadb88bee0a9ac76edb028a0d9dea3d.jpg`,
  },
  {
    id: 'msds-2023',
    title: 'MSDS Material Safety Data Sheet',
    category: 'international',
    badge: 'Export Safety',
    image: `${ASSET_BASE}/uploads/images/20241011/7603c5f75ccbfca7aae6e55226013ff6.webp`,
  },
  {
    id: 'qms-cert',
    title: 'Quality Management System Certification',
    category: 'international',
    badge: 'QMS Certified',
    image: `${ASSET_BASE}/uploads/images/20260804/67a6aaa067674e5f8eaba6f8e947b2d9.webp`,
  },
  {
    id: 'ohsms-cert',
    title: 'Occupational Health & Safety Management',
    category: 'international',
    badge: 'OHSMS',
    image: `${ASSET_BASE}/uploads/images/20260804/475a980759c0e8790b17f0be9fa04f83.webp`,
  },
  {
    id: 'inspection-report',
    title: 'Third-Party Product Type Inspection Report',
    category: 'international',
    badge: 'Type Test',
    image: `${ASSET_BASE}/uploads/images/20241011/d0ea2e169831620103f14306f312d428.jpg`,
  },
  {
    id: 'high-tech',
    title: 'National High-Tech Enterprise Certificate',
    category: 'honor',
    badge: 'National Honor',
    image: `${ASSET_BASE}/uploads/images/20260804/aa4300cfc75248137583515158505f50.webp`,
  },
  {
    id: 'specialized-sme',
    title: '"Specialized & New" Enterprise Recognition',
    category: 'honor',
    badge: 'Provincial SME',
    image: `${ASSET_BASE}/uploads/images/20260804/a84d37641d085307aac97dcfc73147c7.webp`,
  },
  {
    id: 'production-license',
    title: 'National Industrial Product Production License',
    category: 'honor',
    badge: 'Licensed Mfg',
    image: `${ASSET_BASE}/uploads/images/20241011/98285982d72e2d1a01047b5f8ca8f77d.webp`,
  },
  {
    id: 'rd-institution',
    title: 'Certified Industrial R&D Institution',
    category: 'honor',
    badge: 'R&D Center',
    image: `${ASSET_BASE}/uploads/images/20241011/ef3a60ecb838932dd6ecbf036faa1c49.jpg`,
  },
  {
    id: 'hebei-famous',
    title: 'Hebei Famous Brand Enterprise Award',
    category: 'honor',
    badge: 'Famous Brand',
    image: `${ASSET_BASE}/uploads/images/20241011/45972c41434e50f82a8881370089839d.webp`,
  },
  {
    id: 'safety-std',
    title: 'Work Safety Standardization Certificate',
    category: 'honor',
    badge: 'Safety Std',
    image: `${ASSET_BASE}/uploads/images/20241011/0ce60d35ac2bb196733a5ccaff442c3c.webp`,
  },
];

# RetailGenius AI - Product Specification (The Vision)

## 🌟 Concept
A "Canva-like" SaaS platform for retailers to generate high-quality, omnichannel marketing content. Clean, modern, and zero-learning-curve.

## 📱 User Interface (The Client Experience)

### 1. Login & Onboarding
-   **Authentication**: Secure login via Google or Email.
-   **Hook**: "7-Day Free Trial" (Testing without credit card).

### 2. The Dashboard (Control Panel)
A modern sidebar navigation structure:
-   **✨ Nuevo Producto**: The main generator tool.
-   **📚 Historial / Catálogo**: Library of all previously generated items.
-   **⚙️ Mi Marca**: Brand Voice configuration, Logo upload, Color palette.
-   **💳 Suscripción**: Payment & invoice management (Stripe).

### 3. "El Estudio Mágico" (The Core Tool)
A 3-column workflow:

#### Columna 1: Input (La Entrada)
-   **Upload**: Drag & drop (single/multiple).
-   **Quick Edits (AI)**:
    -   🔘 Remove Background.
    -   🔘 Enhance Lighting (Fix dark warehouse photos).
-   **Context Data**:
    -   **Vibe Selector**: Luxury, Casual, Sale, New Collection.
    -   **Product Name** (Optional).
    -   **Price** (Optional, for text inclusion).

#### Columna 2: Processing (The Invisible Brain)
-   **Material Detection**: Goretex, Cotton, Leather...
-   **Color Identification**: Precise color naming.
-   **Trend Analysis**: Matching current fashion trends.
-   **Native Translation**: Recreation (not translation) in ES | CA | FR | EN.

#### Columna 3: Output (Multichannel)
 Organized by Tabs:
-   **🛒 E-commerce (Prestashop/Shopify)**: SEO Title, HTML Description with bullets.
-   **📱 Social Media (Insta/TikTok)**: Short copy, Smart Emojis, 30 Optimized Hashtags.
-   **📧 Email Marketing**: Subject Line, Brief Body.
-   **🌍 Global Language Toggle**: Floating switch to view all outputs in different languages instantly.

## 💾 Backend Features (The Business Logic)
-   **Database (History)**: Cloud storage for all generated "Products" (never lose work).
-   **Brand Profiles**:
    -   *Profile A ("Deportes Manolo")*: Aggressive/Sales tone.
    -   *Profile B ("Boutique Lulú")*: Elegant/Soft tone.
-   **Integrations (Future)**:
    -   "Publicar ahora" (Instagram/FB API).
    -   "Enviar a Shopify".

## 🗺️ Execution Roadmap

### Phase 1: The MVP (Current Status) ✅
-   **Goal**: Validate quality with "Family Store".
-   **Features**: Upload photo -> Get Text. No login, no save. Omnichannel Campaign Planner.
-   **Status**: **COMPLETED**. Ready for internal testing.

### Phase 2: The Private Beta (Next Month) 🚧
-   **Goal**: Test with 3 friendly shops for feedback.
-   **Features**:
    -   **Login System**: Simple User/Pass auth to separate clients.
    -   **Database**: Save generated history so it's not lost on refresh.
    -   **Brand Voice**: Input field to define "Tone" (Aggressive vs Elegant) that persists.

### Phase 3: The SaaS Launch (Public) 🚀
-   **Goal**: Sales & Growth.
-   **Features**:
    -   **Payment Gateway**: Stripe integration for subscriptions.
    -   **Custom Domain**: www.retailgenius.ai.
    -   **Advanced AI**: Background Removal, Lighting Enhancement.
    -   **Integrations**: "Post to Instagram" button.

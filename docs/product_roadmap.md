# 🚀 RetailGenius AI - Roadmap & Feature Ideas

Based on the current MVP (Minimum Viable Product), here is a strategic roadmap to transform this tool into a powerful SaaS platform for retailers in Andorra and beyond.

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

## 💡 "Quick Win" Suggestion
**Implement the "Video Script" generator.** It requires no new infrastructure (just a prompt change) but adds huge value for TikTok/Reels, which are critical for fashion retail right now.

## 🏗️ Technical Strategy (API vs Local)
**Decision (Feb 2026): Stick with Gemini API for MVP.**

-   **Why?**:
    -   **Cost-Effective**: Free tier allows validation without server costs ($0 vs >$300/mo for GPU).
    -   **Visual Intelligence**: Gemini 2.0 Flash is natively multimodal and faster than current open-source alternatives for analyzing images.
-   **Future Migration Trigger**: When the app reaches ~50 paying customers (approx. $1500 MRR), consider migrating to self-hosted models (Llama 3 / Llava) to reduce variable costs and increase privacy control.

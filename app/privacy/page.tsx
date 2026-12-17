import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/privacy");
export default function Page() { return <><PageSchema path="/privacy" /><StorePage kind="privacy" /></>; }

import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/terms");
export default function Page() { return <><PageSchema path="/terms" /><StorePage kind="terms" /></>; }

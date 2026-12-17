import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/faq");
export default function Page() { return <><PageSchema path="/faq" /><StorePage kind="faq" /></>; }

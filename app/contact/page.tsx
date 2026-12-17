import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/contact");
export default function Page() { return <><PageSchema path="/contact" /><StorePage kind="contact" /></>; }

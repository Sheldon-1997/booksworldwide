import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/romance");
export default function Page() { return <><PageSchema path="/romance" /><StorePage kind="romance" /></>; }

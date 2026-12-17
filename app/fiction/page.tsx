import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/fiction");
export default function Page() { return <><PageSchema path="/fiction" /><StorePage kind="fiction" /></>; }

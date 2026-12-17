import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/books");
export default function Page() { return <><PageSchema path="/books" /><StorePage kind="books" /></>; }

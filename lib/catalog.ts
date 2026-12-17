// Sample editions shown across the site.
//
// Every title here is an original sample created for Books Worldwide. The
// titles are invented, carry no author or publisher name, and are shown to
// illustrate how the catalog presents a book. Replace an entry with a client
// title (and its supplied cover files in /public/covers) once a release is
// confirmed.

export type SampleBook = {
  id: number;
  slug: string;
  title: string;
  category: string;
  format: string;
  tagline: string;
  blurb: string;
};

export const catalog: SampleBook[] = [
  { id: 1, slug: "harbor-of-borrowed-light", title: "Harbor of Borrowed Light", category: "Fiction", format: "Hardcover", tagline: "Every keeper leaves a light on for someone.", blurb: "A lighthouse family, a town that keeps its secrets at low tide, and one long summer that changes the shape of the coast." },
  { id: 2, slug: "the-orchard-at-number-nine", title: "The Orchard at Number Nine", category: "Fiction", format: "Paperback", tagline: "Nine trees, three generations, one promise.", blurb: "A tender family story told through the seasons of a small city orchard and the neighbors who tend it." },
  { id: 3, slug: "a-ferry-called-tomorrow", title: "A Ferry Called Tomorrow", category: "Fiction", format: "Hardcover", tagline: "The last crossing of the day always runs late.", blurb: "Strangers share one evening crossing and discover how closely their separate lives have been traveling together." },
  { id: 4, slug: "letters-to-a-northern-town", title: "Letters to a Northern Town", category: "Fiction", format: "Paperback", tagline: "Some letters take a whole winter to arrive.", blurb: "A postmistress, a stack of undelivered mail and a snowed-in town learning to say what it means." },
  { id: 5, slug: "small-hours-wide-rivers", title: "Small Hours, Wide Rivers", category: "Fiction", format: "Hardcover", tagline: "The river remembers every name it was given.", blurb: "Two siblings follow a river home through one sleepless night, trading the stories they never told each other." },
  { id: 6, slug: "paper-boats-on-mill-street", title: "Paper Boats on Mill Street", category: "Fiction", format: "Paperback", tagline: "Small things float further than you think.", blurb: "After the spring floods, the children of Mill Street start a tradition that carries their street through the year." },
  { id: 7, slug: "the-quiet-arithmetic-of-rain", title: "The Quiet Arithmetic of Rain", category: "Fiction", format: "Hardcover", tagline: "Count the days. Then count them again.", blurb: "A retired teacher keeps a ledger of the weather and, without meaning to, a record of everyone she has loved." },
  { id: 8, slug: "the-winter-orchestra", title: "The Winter Orchestra", category: "Fiction", format: "Paperback", tagline: "They rehearsed all season for one cold night.", blurb: "A village orchestra with borrowed instruments prepares the concert that might keep its hall from closing." },
  { id: 9, slug: "the-slow-garden-almanac", title: "The Slow Garden Almanac", category: "Nonfiction", format: "Hardcover", tagline: "A year of planting, waiting and noticing.", blurb: "Month by month notes on soil, seed and patience for gardeners who would rather grow slowly and well." },
  { id: 10, slug: "bread-stone-and-weather", title: "Bread, Stone & Weather", category: "Nonfiction", format: "Hardcover", tagline: "Flour, water, salt and time.", blurb: "A baker's journal of loaves, ovens and the weather that shapes them, with notes for the home kitchen." },
  { id: 11, slug: "notes-from-the-tide-line", title: "Notes from the Tide Line", category: "Nonfiction", format: "Paperback", tagline: "What the sea leaves behind each morning.", blurb: "Essays from a year of dawn walks along one stretch of shore, and what the tide line has to teach." },
  { id: 12, slug: "a-kitchen-of-many-rivers", title: "A Kitchen of Many Rivers", category: "Nonfiction", format: "Hardcover", tagline: "Every family recipe begins as a journey.", blurb: "Recipes and stories gathered from river towns, with the cooks who keep their traditions on the stove." },
  { id: 13, slug: "the-ninth-lamplight", title: "The Ninth Lamplight", category: "Mystery & Thriller", format: "Paperback", tagline: "Eight lamps were lit. Someone was waiting at the ninth.", blurb: "A night watchman notices a lamp that should not be burning, and a quiet street begins to give up its story." },
  { id: 14, slug: "iron-roads-open-sky", title: "Iron Roads, Open Sky", category: "History & Culture", format: "Hardcover", tagline: "How the long rail redrew the map.", blurb: "A sweeping account of the railways that crossed the prairie and the communities that grew beside the line." },
  { id: 15, slug: "the-copper-moon-atlas", title: "The Copper Moon Atlas", category: "Fantasy & Sci-Fi", format: "Paperback", tagline: "Every map of the moon was drawn by a dreamer.", blurb: "An apprentice cartographer inherits an atlas of a moon that should not exist, and the road that leads there." },
  { id: 16, slug: "pip-and-the-paper-kite", title: "Pip and the Paper Kite", category: "Children's", format: "Hardcover", tagline: "Up, up and over the hill!", blurb: "Pip builds a kite from yesterday's newspaper and follows it on the windiest adventure of the year." },
  { id: 17, slug: "the-fox-who-counted-stars", title: "The Fox Who Counted Stars", category: "Children's", format: "Hardcover", tagline: "One star, two stars, three stars, more.", blurb: "A bedtime counting story about a small fox, a very big sky and the comfort of finding your place in it." },
  { id: 18, slug: "milos-marvelous-umbrella", title: "Milo's Marvelous Umbrella", category: "Children's", format: "Paperback", tagline: "Room underneath for everyone.", blurb: "When the rain will not stop, Milo's umbrella turns out to be big enough for the whole neighborhood." },
  { id: 19, slug: "meet-me-at-juniper-street", title: "Meet Me at Juniper Street", category: "Romance", format: "Paperback", tagline: "Two windows, one street, a year of almosts.", blurb: "Neighbors across a narrow street keep missing each other until a shared flower box changes everything." },
  { id: 20, slug: "the-last-dance-in-saffron", title: "The Last Dance in Saffron", category: "Romance", format: "Paperback", tagline: "One more song before the lights come up.", blurb: "A dance teacher and a reluctant student find their rhythm in the final weeks before the studio closes." },
  { id: 21, slug: "field-guide-to-quiet-places", title: "Field Guide to Quiet Places", category: "Nonfiction", format: "Paperback", tagline: "Where to go when you need to hear yourself think.", blurb: "An illustrated companion to trails, shorelines and small corners that reward walking slowly." },
  { id: 22, slug: "the-honey-ledger", title: "The Honey Ledger", category: "History & Culture", format: "Hardcover", tagline: "An account of bees, keepers and sweetness.", blurb: "A natural history of the hive, told through the record books of the people who have kept bees for centuries." },
  { id: 23, slug: "seven-bridges-to-morning", title: "Seven Bridges to Morning", category: "Fiction", format: "Paperback", tagline: "A city crossed on foot before sunrise.", blurb: "One night walk across seven bridges, and the seven conversations that carry a young courier into a new life." },
  { id: 24, slug: "blue-hour-postcards", title: "Blue Hour Postcards", category: "Fiction", format: "Paperback", tagline: "Wish you were here, wherever here is.", blurb: "Linked stories written on the backs of postcards from cities seen only at dusk." },
];

export const frontCover = (book: Pick<SampleBook, "slug">) => `/covers/${book.slug}.webp`;
export const backCover = (book: Pick<SampleBook, "slug">) => `/covers/${book.slug}-back.webp`;
export const bookRender = (slug: string, view: "front" | "back" | "fore") => `/covers/3d/${slug}-${view}.webp`;

export function bookBySlug(slug: string): SampleBook {
  const book = catalog.find((item) => item.slug === slug);
  if (!book) throw new Error(`Unknown sample title: ${slug}`);
  return book;
}

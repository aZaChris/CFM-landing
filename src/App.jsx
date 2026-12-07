import Contact from './components/Contact.jsx';
import Courses from './components/Courses.jsx';
import Footer from './components/Footer.jsx';
import Header from './components/Header.jsx';
import Hero from './components/Hero.jsx';
import Marquee from './components/Marquee.jsx';
import Reviews from './components/Reviews.jsx';
import Rsl from './components/Rsl.jsx';
import Spaces from './components/Spaces.jsx';

export default function App() {
  return (
    <>
      <a className="skip-link" href="#contenuto">
        Vai al contenuto
      </a>
      <Header />
      <main id="contenuto">
        <Hero />
        <Marquee />
        <Courses />
        <Rsl />
        <Spaces />
        <Reviews />
        <Contact />
      </main>
      <Footer />
    </>
  );
}

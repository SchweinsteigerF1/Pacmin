# Maintainer: Schweinsteiger Pacheco Dias <Schweinsteiger.F@Proton.me>
pkgname=pacmin
pkgver=0.1.0
pkgrel=1
pkgdesc="Pacmin - Pacman Inspector"
arch=('any')
url="https://github.com/SchweinsteigerF1/Pacmin"
license=('MIT')
depends=('python' 'python-rich')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/V.$pkgver.tar.gz")
sha256sums=('SKIP')

package() {
    cd "$srcdir/Pacmin-V.$pkgver"
    install -Dm755 "Pacmin/pacmin.py" "$pkgdir/usr/bin/pacmin"
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

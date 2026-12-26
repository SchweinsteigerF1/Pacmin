# Maintainer: Schweinsteiger Pacheco Dias <Schweinsteiger.F@proton.me>
pkgname=pacmin
pkgver=0.1.0
pkgrel=1
pkgdesc="A simple package inspector for Arch Linux"
arch=('any')
url="https://github.com/SchweinsteigerF1/Pacmin"
license=('MIT')
depends=('python' 'python-rich' 'pacman')

source=("$url/archive/refs/tags/V${pkgver}.tar.gz")
sha256sums=('1666f7a73ab44939e5e68266f7f793f6a90b9a0cb896f38c1bb3f2f9e1eb8bbb')

package() {
    cd "$srcdir/Pacmin-${pkgver}"

    install -Dm755 "Pacmin/pacmin.py" \
        "$pkgdir/usr/bin/pacmin"

    install -Dm644 "LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
package chessGameProject;

public class Rook extends Piece{
	public Rook(Color c) {
		super(c);
		value=5;
		first=true;
	}
	public boolean legalMove(Piece[][] board, Position from, Position to) {
		return isStraightLine(from, to)
				&& isNotBlockedInAStraightLine(board,from,to)
				&& canLandOn(board,from,to);
	}
	public String toString() {
		return (this.color == Color.WHITE)? "R":"r";
	}
	
}
